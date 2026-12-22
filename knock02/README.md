# knock02: 注文データの抽出

## お題

注文のリストから、支払い済みの注文のIDを、金額の大きい順に返す。

```python
def get_paid_order_ids(orders: list[dict]) -> list[int]:
```

## 入出力例

```python
orders = [
    {"id": 1, "amount": 500, "status": "paid"},
    {"id": 2, "amount": 1200, "status": "pending"},
    {"id": 3, "amount": 3000, "status": "paid"},
    {"id": 4, "amount": 800, "status": "cancelled"},
]

get_paid_order_ids(orders)  # [3, 1]
```

## 条件

1. 支払い済みは `status` が `"paid"` の注文
2. 内包表記と `sorted` を使う
3. 引数の `orders` は変更しない
4. テストを3つ以上書く
5. pytest、`ruff check`、`ruff format --check` がすべて通る
