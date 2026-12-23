class InvalidAmountError(Exception):
    """入出金額が不正"""


class InsufficientFundsError(Exception):
    """出金できない"""


class BankAccount:
    def __init__(self, name: str, balance: int = 0):
        self.name = name
        self._balance = balance

    @property
    def balance(self) -> int:
        return self._balance

    def deposit(self, amount: int) -> int:
        if amount <= 0:
            raise InvalidAmountError("金額が0以下です")
        self._balance += amount
        return self._balance

    def withdraw(self, amount: int) -> int:
        # 入力を先に検証
        if amount <= 0:
            raise InvalidAmountError("金額が0以下です")
        if amount > self._balance:
            raise InsufficientFundsError("残高を超える出金です")
        self._balance -= amount
        return self._balance
