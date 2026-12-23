# knock04: クラス

## お題

銀行口座を表すクラス `BankAccount` を作る。

```python
account = BankAccount("sato", 1000)
account.deposit(500)  # 残高は 1500
account.withdraw(200)  # 残高は 1300
account.balance  # 1300
```

## 仕様

| 操作 | 結果 |
|---|---|
| `BankAccount("sato")` | 残高 0 で作成 |
| `deposit(amount)` | 残高が増える |
| `withdraw(amount)` | 残高が減る |
| 入金や出金の金額が 0 以下 | `InvalidAmountError`(残高は変わらない) |
| 残高を超える出金 | `InsufficientFundsError`(残高は変わらない) |

## 条件

1. 2つの例外は自分で定義する
2. `balance` は読み取り専用にする(`account.balance = 100` はエラーになる)
3. 口座を2つ作っても、残高が互いに影響しない
4. 仕様の表と、条件2と3をテストする
5. pytest、`ruff check`、`ruff format --check` がすべて通る
