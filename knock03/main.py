PRICES = {"apple": 100, "banana": 80, "orange": 120}


class ProductNotFoundError(Exception):
    """存在しない商品"""


class InvalidQuantityError(Exception):
    """個数が不正"""


def calc_total(cart: dict[str, int]) -> int:
    total = 0
    for product_name, count in cart.items():
        if product_name not in PRICES:
            raise ProductNotFoundError(f"{product_name}は存在しません")
        if count <= 0:
            raise InvalidQuantityError(f"{product_name}の個数が{count}で不正です")
        total += PRICES[product_name] * count
    return total
