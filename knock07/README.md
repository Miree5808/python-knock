# knock07: 型ヒントとモジュール分割

## お題

会員の一覧を扱う処理を、型の定義と処理の2つのファイルに分けて作る。

## ファイル構成

```
knock07/
  __init__.py
  models.py        # 型の定義
  members.py       # 処理
  test_members.py  # テスト
```

## 型の定義(models.py)

このまま使う。

```python
from dataclasses import dataclass
from typing import Literal

Plan = Literal["free", "paid"]


@dataclass
class Member:
    id: int
    name: str
    plan: Plan
    email: str | None = None
```

- `Literal["free", "paid"]`: 値は `"free"` か `"paid"` のどちらか
- `str | None`: 文字列か `None` のどちらか

## 作る関数(members.py)

引数と戻り値の型ヒントは自分で考える。

| 関数 | 引数 | 返すもの |
|---|---|---|
| `find_member` | 会員の一覧、会員ID | そのIDの会員。いなければ `None` |
| `group_names_by_plan` | 会員の一覧 | プランごとの会員名の一覧 |
| `get_contact` | 会員の一覧、会員ID | 連絡先の文字列 |

## 使用例

```python
from knock07.members import find_member, get_contact, group_names_by_plan
from knock07.models import Member

members = [
    Member(1, "sato", "free", "sato@example.com"),
    Member(2, "suzuki", "paid"),
]

find_member(members, 2)  # Member(id=2, name='suzuki', plan='paid', email=None)
find_member(members, 9)  # None

group_names_by_plan(members)  # {"free": ["sato"], "paid": ["suzuki"]}

get_contact(members, 1)  # "sato@example.com"
get_contact(members, 2)  # "未登録"
get_contact(members, 9)  # "会員がいません"
```

## 仕様

| 操作 | 結果 |
|---|---|
| `find_member`: IDが一致する会員がいる | その `Member` |
| `find_member`: いない | `None` |
| `group_names_by_plan`: 会員がいる | 名前は、一覧に並んでいる順 |
| `group_names_by_plan([])` | `{"free": [], "paid": []}` |
| `get_contact`: メールアドレスがある | そのメールアドレス |
| `get_contact`: メールアドレスが `None` | `"未登録"` |
| `get_contact`: 会員がいない | `"会員がいません"` |

## 条件

1. `uv add --dev mypy` で mypy を追加する
2. すべての関数の引数と戻り値に型ヒントを書く
3. `Any` は使わない
4. `get_contact` は `find_member` を使う
5. 引数の一覧は変更しない
6. 仕様の表をテストする
7. pytest、`ruff check`、`ruff format --check`、`uv run mypy knock07` がすべて通る
