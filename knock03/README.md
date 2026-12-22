# knock03: エラーと例外

## お題

商品の注文を受けて、合計金額を返す。不正な注文は例外で知らせる。

```python
PRICES = {"apple": 100, "banana": 80, "orange": 120}


def calc_total(cart: dict[str, int]) -> int:
```

`cart` は「商品名: 個数」の辞書。

## 仕様

| 入力 | 結果 |
|---|---|
| `{"apple": 2, "banana": 1}` | `280` |
| `{}` | `0` |
| `{"melon": 1}`(存在しない商品) | `ProductNotFoundError` |
| `{"apple": 0}` や `{"apple": -1}` | `InvalidQuantityError` |

## 条件

1. 2つの例外は自分で定義する
2. エラーメッセージに、原因の商品名や個数を含める
3. 仕様の表のパターンをテストする
4. pytest、`ruff check`、`ruff format --check` がすべて通る
