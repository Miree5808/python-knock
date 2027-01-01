import pytest

from knock10.main import Section, temporary_value


def test_section_1():
    log = []
    with Section(log, "掃除"):
        log.append("作業")
    assert log == ["開始: 掃除", "作業", "終了: 掃除"]


def test_section_2():
    log = []
    with pytest.raises(ValueError), Section(log, "掃除"):
        raise ValueError("テスト用のエラー")
    assert log == ["開始: 掃除", "終了: 掃除"]


def test_temporary_value_1():
    config = {"debug": False}
    with temporary_value(config, "debug", True):
        assert config == {"debug": True}
    assert config == {"debug": False}


def test_temporary_value_2():
    config = {"debug": False}
    with temporary_value(config, "user", "sato"):
        assert config == {"debug": False, "user": "sato"}
    assert config == {"debug": False}


def test_temporary_value_3():
    config = {"debug": False}
    with pytest.raises(ValueError), temporary_value(config, "debug", True):
        raise ValueError("テスト用のエラー")
    assert config == {"debug": False}
