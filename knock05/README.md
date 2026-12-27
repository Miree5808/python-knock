# knock05: JSONファイルの読み書き

## お題

タスクをJSONファイルに保存する、簡単なタスク管理を作る。

```python
@dataclass
class Task:
    id: int
    title: str
    done: bool = False


def load_tasks(path: Path) -> list[Task]:


def save_tasks(path: Path, tasks: list[Task]) -> None:


def add_task(path: Path, title: str) -> Task:
```

## 保存形式

```json
[
  {"id": 1, "title": "牛乳を買う", "done": false}
]
```

## 仕様

| 操作 | 結果 |
|---|---|
| `load_tasks`: ファイルがない | `[]` |
| `load_tasks`: JSONとして壊れている | `InvalidDataError` |
| `save_tasks` した内容を `load_tasks` する | 同じ内容の `Task` のリスト |
| `add_task`: 1件目 | `id` が 1 のタスクを保存して返す |
| `add_task`: 2件目以降 | `id` は、今ある最大の `id` + 1 |
| `add_task`: `title` が空文字 | `EmptyTitleError`(ファイルは変わらない) |

## 条件

1. 2つの例外は自分で定義する
2. `Task` は `dataclass` を使う
3. ファイルは UTF-8 で読み書きし、日本語はファイル内でもそのまま読めるようにする
4. テストでは pytest の `tmp_path` を使い、リポジトリ内にJSONファイルを作らない
5. 仕様の表をテストする
6. pytest、`ruff check`、`ruff format --check` がすべて通る
