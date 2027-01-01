import pytest

from knock09.main import InvalidTimesError, log_call, retry


def test_log_call_1(capsys):
    @log_call
    def add(a, b):
        return a + b

    result = add(1, 2)
    assert result == 3
    assert capsys.readouterr().out == "add を呼び出しました\n"


def test_retry_1():
    calls = []

    @retry(3)
    def connect():
        calls.append(1)
        if len(calls) < 3:
            raise ConnectionError("接続に失敗しました")
        return "成功"

    result = connect()
    assert result == "成功"
    assert len(calls) == 3


def test_retry_2():
    calls = []

    @retry(3)
    def connect():
        calls.append(1)
        raise ConnectionError("接続に失敗しました")

    with pytest.raises(ConnectionError):
        connect()

    assert len(calls) == 3


def test_retry_3():
    with pytest.raises(InvalidTimesError):
        retry(0)


def test_retry_4():  # 1回目で成功
    calls = []

    @retry(3)
    def connect():
        calls.append(1)
        return "成功"

    assert connect() == "成功"
    assert len(calls) == 1


def test_retry_5():  # 別の例外は呼び直さない
    calls = []

    @retry(3)
    def connect():
        calls.append(1)
        raise ValueError("値が不正です")

    with pytest.raises(ValueError):
        connect()

    assert len(calls) == 1


def test_name():  # __name__ は元のまま
    @log_call
    def add(a, b):
        return a + b

    @retry(3)
    def connect():
        return "成功"

    assert add.__name__ == "add"
    assert connect.__name__ == "connect"
