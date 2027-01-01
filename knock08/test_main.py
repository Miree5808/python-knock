from datetime import date

import pytest

from knock08.main import (
    InvalidDaysError,
    NaiveDatetimeError,
    count_overdue_days,
    get_due_date,
    to_jst,
)


def test_get_due_date_1():
    assert get_due_date(date(2026, 12, 25)) == date(2027, 1, 8)


def test_get_due_date_2():
    assert get_due_date(date(2028, 2, 28), 1) == date(2028, 2, 29)


def test_get_due_date_3():
    with pytest.raises(InvalidDaysError) as e:
        get_due_date(date(2026, 12, 25), 0)
    assert str(e.value) == "日数が不正です"


def test_count_overdue_days_1():
    assert count_overdue_days(date(2027, 1, 8), date(2027, 1, 11)) == 3


def test_count_overdue_days_2():
    assert count_overdue_days(date(2027, 1, 8), date(2027, 1, 5)) == 0


def test_count_overdue_days_3():
    assert count_overdue_days(date(2027, 1, 8), date(2027, 1, 8)) == 0


def test_to_jst_1():
    assert to_jst("2026-12-31T20:30:00+00:00") == "2027-01-01 05:30"


def test_to_jst_2():
    assert to_jst("2027-01-01T09:00:00+09:00") == "2027-01-01 09:00"


def test_to_jst_3():
    with pytest.raises(NaiveDatetimeError) as e:
        to_jst("2027-01-01T09:00:00")
    assert str(e.value) == "タイムゾーンがありません"


def test_to_jst_4():
    with pytest.raises(ValueError):
        to_jst("abc")
