import json
from dataclasses import asdict, dataclass
from pathlib import Path


class InvalidDataError(Exception):
    """JSONが壊れている"""


class EmptyTitleError(Exception):
    """title が空文字"""


@dataclass
class Task:
    id: int
    title: str
    done: bool = False


def load_tasks(path: Path) -> list[Task]:
    if not path.exists():
        return []
    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        raise InvalidDataError("JSONが壊れています") from e
    # [Task(task["id"], task["title"], task["done"]) for task in data] と同じ
    return [Task(**task) for task in data]


def save_tasks(path: Path, tasks: list[Task]) -> None:
    data = [asdict(task) for task in tasks]
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def add_task(path: Path, title: str) -> Task:
    if not title:
        raise EmptyTitleError("titleが空です")
    tasks = load_tasks(path)
    ids = [task.id for task in tasks]
    max_id = max(ids, default=0) + 1
    new_task = Task(max_id, title)
    tasks.append(new_task)
    save_tasks(path, tasks)
    return new_task
