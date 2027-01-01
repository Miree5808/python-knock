# knock10: コンテキストマネージャ

## お題

`with` 文で使える道具を2つ作る。

## コンテキストマネージャとは

`with` に入るときと抜けるときに、決まった処理を自動で実行する仕組み。ファイルを開くと自動で閉じてくれる `with path.open() as f:` も、この仕組みを使っている。

「後片付けを忘れない」ためのもので、途中でエラーが出ても後片付けは実行される。

### 書き方1: クラス

`__enter__` と `__exit__` の2つのメソッドを持つクラスを作る。次のコードは、そのまま実行できる。

```python
class Door:
    def __enter__(self):  # with に入るときに呼ばれる
        print("ドアを開ける")

    def __exit__(self, exc_type, exc_value, traceback):  # 抜けるときに呼ばれる
        print("ドアを閉める")


with Door():
    print("部屋に入る")
# ドアを開ける
# 部屋に入る
# ドアを閉める

try:
    with Door():
        raise ValueError("忘れ物")
except ValueError as e:
    print(e)
# ドアを開ける
# ドアを閉める
# 忘れ物
```

- `__exit__` の3つの引数には、起きたエラーの情報が入る。今回は中身を使わないが、書く必要はある
- `__exit__` が何も返さなければ、エラーは `with` の外にそのまま伝わる

### 書き方2: 関数

`@contextmanager` を付けた関数でも作れる。`yield` より前が入るときの処理、後が抜けるときの処理になる。

```python
from contextlib import contextmanager


@contextmanager
def door():
    print("ドアを開ける")  # with に入るとき
    try:
        yield  # ここで with の中身が動く
    finally:
        print("ドアを閉める")  # with を抜けるとき


with door():
    print("部屋に入る")
# ドアを開ける
# 部屋に入る
# ドアを閉める
```

`finally` の中は、エラーが出ても出なくても実行される。

## 作るもの(main.py)

定義は次のとおりにする。

```python
class Section:  # クラスで作る
    def __init__(self, log: list[str], name: str) -> None:

    def __enter__(self) -> None:

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:


def temporary_value[K, V](data: dict[K, V], key: K, value: V) -> Generator[None]:  # 関数で作る
```

| 型ヒント | 意味 | 読み込み方 |
|---|---|---|
| `type[BaseException] \| None` | エラーのクラス。エラーがなければ `None` | 不要 |
| `BaseException \| None` | 起きたエラー。なければ `None` | 不要 |
| `TracebackType \| None` | エラーが起きた場所の情報。なければ `None` | `from types import TracebackType` |
| `Generator[None]` | `yield` で何も渡さない関数の戻り値 | `from collections.abc import Generator` |
| `[K, V]` | キーの型を `K`、値の型を `V` と呼ぶ宣言 | 不要 |

| 名前 | すること |
|---|---|
| `Section` | `with` に入るときに `開始: name`、抜けるときに `終了: name` を `log` のリストに追加する |
| `temporary_value` | `with` の中だけ `data[key]` を `value` にして、抜けたら元に戻す |

## 使用例

呼び出す側のコード。`main.py` には書かない。

```python
from knock10.main import Section, temporary_value

log: list[str] = []
with Section(log, "掃除"):
    log.append("作業")
print(log)  # ['開始: 掃除', '作業', '終了: 掃除']

config: dict[str, object] = {
    "debug": False
}  # 値の型を object にすると、文字列も入れられる
with temporary_value(config, "debug", True):
    print(config)  # {'debug': True}
print(config)  # {'debug': False}

with temporary_value(config, "user", "sato"):
    print(config)  # {'debug': False, 'user': 'sato'}
print(config)  # {'debug': False}
```

## 仕様

| 操作 | 結果 |
|---|---|
| `Section` の `with` を抜ける | `log` に開始、中の処理、終了の順で並ぶ |
| `Section` の `with` の中でエラー | 終了は記録され、エラーはそのまま伝わる |
| `temporary_value` の `with` の中 | `data[key]` は `value` |
| `temporary_value` の `with` を抜ける | 元の値に戻る |
| キーがもともとない | 抜けたら、そのキーは削除される |
| `temporary_value` の `with` の中でエラー | 元に戻り、エラーはそのまま伝わる |

## 条件

1. `Section` は `__enter__` と `__exit__` を持つクラスにする
2. `temporary_value` は `contextlib.contextmanager` を使う
3. 仕様の表をテストする
4. 関数とメソッドの引数と戻り値に型ヒントを書く
5. pytest、`ruff check`、`ruff format --check`、`uv run mypy knock10` がすべて通る
