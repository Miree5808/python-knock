import json

import pytest

from knock05.main import (
    EmptyTitleError,
    InvalidDataError,
    Task,
    add_task,
    load_tasks,
    save_tasks,
)


def test_load_tasks_1(tmp_path):
    d = tmp_path / "sub"
    p = d / "test.json"
    assert load_tasks(p) == []


def test_load_tasks_2(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    p = d / "test.json"
    p.write_text("broken")
    with pytest.raises(InvalidDataError) as e:
        load_tasks(p)
    assert str(e.value) == "JSONが壊れています"


def test_load_tasks_3(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    p = d / "test.json"
    tasks = [Task(1, "牛乳を買う")]
    save_tasks(p, tasks)
    assert load_tasks(p) == tasks


def test_save_tasks(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    p = d / "test.json"
    tasks = [Task(1, "牛乳を買う", False)]
    save_tasks(p, tasks)
    text = p.read_text(encoding="utf-8")
    data = json.loads(text)
    assert data == [{"id": 1, "title": "牛乳を買う", "done": False}]


def test_add_task_1(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    p = d / "test.json"
    assert add_task(p, "牛乳を買う").id == 1


def test_add_task_2(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    p = d / "test.json"
    tasks = [Task(1, "牛乳を買う")]
    save_tasks(p, tasks)
    assert add_task(p, "コーヒーを買う").id == 2


def test_add_task_3(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    p = d / "test.json"
    tasks = [Task(5, "牛乳を買う")]
    save_tasks(p, tasks)
    assert add_task(p, "コーヒーを買う").id == 6


def test_add_task_4(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    p = d / "test.json"
    add_task(p, "牛乳を買う")
    before_tasks = load_tasks(p)
    with pytest.raises(EmptyTitleError) as e:
        add_task(p, "")
    assert str(e.value) == "titleが空です"
    assert load_tasks(p) == before_tasks
