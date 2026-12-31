import pytest

from knock06.main import (
    Discount,
    FixedDiscount,
    InvalidDiscountError,
    InvalidPriceError,
    PercentDiscount,
    best_price,
)


def test_fixed_discount_1():
    assert FixedDiscount(300).apply(1000) == 700


def test_fixed_discount_2():
    assert FixedDiscount(300).apply(200) == 0


def test_percent_discount_1():
    assert PercentDiscount(10).apply(999) == 899


def test_percent_discount_2():
    assert PercentDiscount(100).apply(1000) == 0


def test_invalid_discount_1():
    with pytest.raises(InvalidDiscountError) as e:
        FixedDiscount(0)
    assert str(e.value) == "割引額が不正です"


def test_invalid_discount_2():
    with pytest.raises(InvalidDiscountError) as e:
        PercentDiscount(0)
    assert str(e.value) == "割引率が不正です"


def test_invalid_discount_3():
    with pytest.raises(InvalidDiscountError) as e:
        PercentDiscount(101)
    assert str(e.value) == "割引率が不正です"


def test_invalid_price_1():
    with pytest.raises(InvalidPriceError) as e:
        FixedDiscount(300).apply(-1)
    assert str(e.value) == "対象金額が不正です"


def test_invalid_price_2():
    with pytest.raises(InvalidPriceError) as e:
        PercentDiscount(10).apply(-1)
    assert str(e.value) == "対象金額が不正です"


def test_best_price_1():
    assert best_price(1000, [FixedDiscount(300), PercentDiscount(50)]) == 500


def test_best_price_2():
    assert best_price(1000, []) == 1000


def test_discount():
    with pytest.raises(TypeError):
        Discount()
