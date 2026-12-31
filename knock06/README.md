# knock06: 継承

## お題

割引を表すクラスを作り、一番安くなる価格を返す。

```python
class Discount(ABC):
    def apply(self, price: int) -> int:


class FixedDiscount(Discount):  # 定額引き


class PercentDiscount(Discount):  # 割合引き


def best_price(price: int, discounts: list[Discount]) -> int:
```

## 使用例

```python
FixedDiscount(300).apply(1000)  # 700
PercentDiscount(10).apply(1000)  # 900

best_price(1000, [FixedDiscount(300), PercentDiscount(50)])  # 500
```

## 仕様

| 操作 | 結果 |
|---|---|
| `FixedDiscount(300).apply(1000)` | `700` |
| `FixedDiscount(300).apply(200)` | `0`(マイナスにはならない) |
| `PercentDiscount(10).apply(999)` | `899`(割引後の価格の端数は切り捨て) |
| `PercentDiscount(100).apply(1000)` | `0` |
| `FixedDiscount` の金額が 0 以下 | `InvalidDiscountError` |
| `PercentDiscount` の割合が 1〜100 の外 | `InvalidDiscountError` |
| どちらの割引でも `apply(-1)` | `InvalidPriceError` |
| `best_price` | 割引を1つずつ適用して、一番安い価格を返す(重ねがけはしない) |
| `best_price(1000, [])` | `1000` |
| `Discount()` | `TypeError`(Python の組み込み例外) |

## 条件

1. `InvalidDiscountError` と `InvalidPriceError` の2つの例外は自分で定義する
2. `Discount` は `abc` モジュールを使った抽象基底クラスにする
3. 価格が負かどうかの検査は、`Discount` の1か所だけに書く
4. `best_price` では、割引の種類による分岐(`if` や `isinstance`)を書かない
5. 仕様の表をテストする
6. pytest、`ruff check`、`ruff format --check` がすべて通る
