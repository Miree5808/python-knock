import pytest

from knock04.main import BankAccount, InsufficientFundsError, InvalidAmountError


def test_create():
    account = BankAccount("sato")
    assert account.balance == 0


def test_deposit():
    account = BankAccount("sato", 1000)
    account.deposit(500)
    assert account.balance == 1500


def test_withdraw():
    account = BankAccount("sato", 1000)
    account.withdraw(500)
    assert account.balance == 500


def test_invalid_amount_1():
    account = BankAccount("sato", 1000)
    with pytest.raises(InvalidAmountError) as e:
        account.deposit(0)
    assert str(e.value) == "金額が0以下です"
    assert account.balance == 1000


def test_invalid_amount_2():
    account = BankAccount("sato", 1000)
    with pytest.raises(InvalidAmountError) as e:
        account.withdraw(-1)
    assert str(e.value) == "金額が0以下です"
    assert account.balance == 1000


def test_insufficient_funds():
    account = BankAccount("sato", 1000)
    with pytest.raises(InsufficientFundsError) as e:
        account.withdraw(1500)
    assert str(e.value) == "残高を超える出金です"
    assert account.balance == 1000


def test_read_only():
    account = BankAccount("sato", 1000)
    with pytest.raises(AttributeError):
        account.balance = 100


def test_effect():
    account_1 = BankAccount("sato", 1000)
    account_2 = BankAccount("suzuki", 1500)
    account_1.deposit(1000)
    assert account_1.balance == 2000
    assert account_2.balance == 1500
