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

## デコレータとは

関数を受け取って、新しい関数を返す関数。`@shout` を付けるのは、`greet = shout(greet)` と書くのと同じ意味になる。

次のコードは、そのまま実行できる。

```python
from functools import wraps


# 引数なしのデコレータ: 関数を受け取って、関数を返す
def shout(func):
    @wraps(func)  # __name__ などを元の関数のままにする
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)  # 元の関数を呼ぶ
        return result.upper()  # 結果を大文字にして返す

    return wrapper


@shout
def greet(name):
    return f"hello, {name}"


# 引数ありのデコレータ: 引数を受け取って、デコレータを返す
def add_prefix(prefix):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            return prefix + func(*args, **kwargs)

        return wrapper

    return decorator


@add_prefix("[info] ")
def status(code):
    return f"code={code}"


print(greet("sato"))  # HELLO, SATO
print(status(200))  # [info] code=200
print(greet.__name__)  # greet
```

## テストのヒント

表示された文字は、pytest の `capsys` で受け取れる。

```python
def test_print(capsys):
    print("hello")
    assert capsys.readouterr().out == "hello\n"
```
