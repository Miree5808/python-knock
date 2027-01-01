# knock11: URL の構造

## お題

URL を部分ごとに分ける処理と、部品から URL を組み立てる処理を作る。

## 作るもの(main.py)

定義は次のとおりにする。

```python
@dataclass
class UrlParts:
    scheme: str
    host: str
    port: int
    path: str
    query: dict[str, str]


def parse_url(url: str) -> UrlParts:


def build_url(base: str, path: str, params: dict[str, str]) -> str:
```

| 名前 | すること |
|---|---|
| `parse_url` | URL の文字列を `UrlParts` にする |
| `build_url` | 先頭部分、パス、クエリパラメータから URL を組み立てる |

標準ライブラリの `urllib.parse` にある `urlsplit`、`parse_qsl`、`urlencode` を使う。

## 使用例

呼び出す側のコード。`main.py` には書かない。

```python
from knock11.main import build_url, parse_url

parse_url("https://example.com/users?page=2&sort=name")
# UrlParts(scheme='https', host='example.com', port=443, path='/users', query={'page': '2', 'sort': 'name'})

parse_url("http://localhost:8000")
# UrlParts(scheme='http', host='localhost', port=8000, path='/', query={})

build_url("https://example.com", "/users", {"page": "2"})
# 'https://example.com/users?page=2'
```

## 仕様

| 操作 | 結果 |
|---|---|
| `parse_url`: ポートの指定がない | `http` は 80、`https` は 443 |
| `parse_url`: ポートの指定がある | その番号 |
| `parse_url`: パスがない | `path` は `"/"` |
| `parse_url`: クエリがない | `query` は `{}` |
| `parse_url("https://example.com/search?q=%E7%8C%AB&tag=")` | `query` は `{"q": "猫", "tag": ""}` |
| `parse_url`: 同じキーが2回ある(`?a=1&a=2`) | 後の値を使う |
| `parse_url`: `http` と `https` 以外、またはホストがない | `InvalidUrlError` |
| `build_url("https://example.com/", "/users", {})` | `"https://example.com/users"`(`/` は重ねず、`?` も付けない) |
| `build_url("https://example.com", "search", {"q": "黒 猫"})` | `"https://example.com/search?q=%E9%BB%92+%E7%8C%AB"` |

## 条件

1. `InvalidUrlError` は自分で定義する
2. 文字列の `split` で URL を分解しない(`urllib.parse` を使う)
3. 仕様の表をテストする
4. 関数の引数と戻り値に型ヒントを書く
5. pytest、`ruff check`、`ruff format --check`、`uv run mypy knock11` がすべて通る
