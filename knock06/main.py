from abc import ABC, abstractmethod


class InvalidDiscountError(Exception):
    """割引が不正"""


class InvalidPriceError(Exception):
    """金額が不正"""


class Discount(ABC):
    def apply(self, price: int) -> int:
        if price < 0:
            raise InvalidPriceError("対象金額が不正です")
        return self._calculate(price)

    @abstractmethod
    def _calculate(self, price: int) -> int:
        """割引後の価格を返す"""


class FixedDiscount(Discount):
    def __init__(self, discount_value: int):
        if discount_value <= 0:
            raise InvalidDiscountError("割引額が不正です")
        self.discount_value = discount_value

    def _calculate(self, price: int) -> int:
        return max(price - self.discount_value, 0)


class PercentDiscount(Discount):
    def __init__(self, discount_rate: int):
        if not 1 <= discount_rate <= 100:
            raise InvalidDiscountError("割引率が不正です")
        self.discount_rate = discount_rate

    def _calculate(self, price: int) -> int:
        # 小数点以下切り捨て
        return price * (100 - self.discount_rate) // 100


def best_price(price: int, discounts: list[Discount]) -> int:
    prices = []
    for discount in discounts:
        prices.append(discount.apply(price))
    return min(prices, default=price)
