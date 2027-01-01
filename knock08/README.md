# knock08: 日時

## お題

本の貸出で使う日付の計算と、日時の日本時間への変換を作る。

## 作る関数(main.py)

引数と戻り値の型ヒントは、下の定義のとおりにする。

```python
def get_due_date(borrowed_on: date, days: int = 14) -> date:


def count_overdue_days(due_date: date, today: date) -> int:


def to_jst(text: str) -> str:
```

| 関数 | すること |
|---|---|
| `get_due_date` | 借りた日の `days` 日後を、返却期限として返す |
| `count_overdue_days` | 返却期限を何日過ぎたかを返す |
| `to_jst` | ISO 8601 形式の日時の文字列を、日本時間の `"YYYY-MM-DD HH:MM"` にする |

## 使用例

```python
from datetime import date

from knock08.main import count_overdue_days, get_due_date, to_jst

get_due_date(date(2026, 12, 25))  # date(2027, 1, 8)
get_due_date(date(2026, 12, 25), 7)  # date(2027, 1, 1)

count_overdue_days(date(2027, 1, 8), date(2027, 1, 11))  # 3
count_overdue_days(date(2027, 1, 8), date(2027, 1, 5))  # 0

to_jst("2026-12-31T20:30:00+00:00")  # "2027-01-01 05:30"
```

## 仕様

| 操作 | 結果 |
|---|---|
| `get_due_date(date(2026, 12, 25))` | `date(2027, 1, 8)`(年をまたぐ) |
| `get_due_date(date(2028, 2, 28), 1)` | `date(2028, 2, 29)`(うるう年) |
| `get_due_date` の `days` が 0 以下 | `InvalidDaysError` |
| `count_overdue_days`: 今日が期限より後 | 過ぎた日数 |
| `count_overdue_days`: 今日が期限の当日か、それより前 | `0` |
| `to_jst("2026-12-31T20:30:00+00:00")` | `"2027-01-01 05:30"` |
| `to_jst("2027-01-01T09:00:00+09:00")` | `"2027-01-01 09:00"` |
| `to_jst("2027-01-01T09:00:00")`(タイムゾーンがない) | `NaiveDatetimeError` |
| `to_jst("abc")` | `ValueError`(Python の組み込み例外) |

## 条件

1. `InvalidDaysError` と `NaiveDatetimeError` の2つの例外は自分で定義する
2. 関数の中で `date.today()` や `datetime.now()` を呼ばない(今日の日付は引数で受け取る)
3. 日本時間への変換には `ZoneInfo("Asia/Tokyo")` を使う
4. 仕様の表をテストする
5. pytest、`ruff check`、`ruff format --check`、`uv run mypy knock08` がすべて通る

## 日時の基本

| 型 | 表すもの |
|---|---|
| `date` | 日付 |
| `datetime` | 日付と時刻 |
| `timedelta` | 時間の長さ(10日間など) |

次のコードは、そのまま実行できる。

```python
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

# date: 日付だけ
start = date(2027, 3, 1)
print(start + timedelta(days=10))  # 2027-03-11

# date どうしを引くと timedelta になる
diff = date(2027, 3, 15) - start
print(diff.days)  # 14

# datetime: 日付と時刻。文字列から作る
meeting = datetime.fromisoformat("2027-03-01T10:00:00+00:00")
print(meeting.tzinfo)  # UTC

# 日本時間に変換して、好きな形の文字列にする
meeting_jst = meeting.astimezone(ZoneInfo("Asia/Tokyo"))
print(meeting_jst.strftime("%Y-%m-%d %H:%M"))  # 2027-03-01 19:00

# タイムゾーンがない文字列から作ると、tzinfo は None
naive = datetime.fromisoformat("2027-03-01T10:00:00")
print(naive.tzinfo)  # None
```

末尾の `+00:00` や `+09:00` がタイムゾーンで、協定世界時(UTC)との時差を表す。
