import pytest

from knock03.main import InvalidQuantityError, ProductNotFoundError, calc_total

CART1 = {"apple": 2, "banana": 1}
CART2 = {}
CART3 = {"melon": 1}
CART4 = {"apple": 0}
CART5 = {"apple": -1}


def test_calc_total_1():
    assert calc_total(CART1) == 280


def test_calc_total_2():
    assert calc_total(CART2) == 0


def test_calc_total_3():
    with pytest.raises(ProductNotFoundError) as e:
        calc_total(CART3)
    assert str(e.value) == "melonは存在しません"


@pytest.mark.parametrize(
    "cart, expected",
    [
        (CART4, "appleの個数が0で不正です"),
        (CART5, "appleの個数が-1で不正です"),
    ],
)
def test_calc_total_4(cart, expected):
    with pytest.raises(InvalidQuantityError) as e:
        calc_total(cart)
    assert str(e.value) == expected
