# knock09: デコレータ

## お題

関数に機能を足すデコレータを2つ作る。

## 作るもの(main.py)

定義は次のとおりにする。このお題では、型ヒントを付けなくてよい。

```python
def log_call(func):


def retry(times):
```

| 名前 | すること |
|---|---|
| `log_call` | 元の関数を呼ぶ前に、`関数名 を呼び出しました` と表示する |
| `retry` | `ConnectionError` が出たら呼び直す。呼ぶ回数は、最初の1回を含めて最大 `times` 回 |

## 使用例

呼び出す側のコード。`main.py` には書かない。`calls` と `connect` は `retry` を試すための仕掛けなので、テストの中に書く。

```python
from knock09.main import log_call, retry


@log_call
def add(a, b):
    return a + b


print(add(1, 2))
# add を呼び出しました
# 3


calls = []


@retry(3)
def connect():
    calls.append(1)  # 呼ばれた回数を記録する
    if len(calls) < 3:
        raise ConnectionError("接続に失敗しました")
    return "成功"


print(connect())  # 成功
print(len(calls))  # 3
```

## 仕様

| 操作 | 結果 |
|---|---|
| `log_call` を付けた関数を呼ぶ | `関数名 を呼び出しました` と表示し、元の戻り値を返す |
| `retry(3)`: 1回目で成功 | 呼ぶのは1回だけ |
| `retry(3)`: 2回失敗して3回目で成功 | 3回目の戻り値を返す |
| `retry(3)`: 3回とも失敗 | 最後の `ConnectionError` を送出する |
| `retry(3)`: `ConnectionError` 以外の例外 | 呼び直さず、そのまま送出する |
| `retry(0)` | `InvalidTimesError` |
| どちらのデコレータを付けても | 関数の `__name__` は元のまま |

## 条件

1. `InvalidTimesError` は自分で定義する
2. `functools.wraps` を使う
3. 仕様の表をテストする
4. pytest、`ruff check`、`ruff format --check` がすべて通る
