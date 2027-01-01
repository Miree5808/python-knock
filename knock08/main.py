from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo


class InvalidDaysError(Exception):
    """日数が不正"""


class NaiveDatetimeError(Exception):
    """タイムゾーンが不正"""


def get_due_date(borrowed_on: date, days: int = 14) -> date:
    if days <= 0:
        raise InvalidDaysError("日数が不正です")
    return borrowed_on + timedelta(days=days)


def count_overdue_days(due_date: date, today: date) -> int:
    return max((today - due_date).days, 0)


def to_jst(text: str) -> str:
    dt = datetime.fromisoformat(text)
    if dt.tzinfo is None:
        raise NaiveDatetimeError("タイムゾーンがありません")
    return dt.astimezone(ZoneInfo("Asia/Tokyo")).strftime("%Y-%m-%d %H:%M")
