def get_paid_order_ids(orders: list[dict]) -> list[int]:
    paid_orders = [order for order in orders if order["status"] == "paid"]
    desc_orders = sorted(paid_orders, key=lambda order: order["amount"], reverse=True)
    return [order["id"] for order in desc_orders]
