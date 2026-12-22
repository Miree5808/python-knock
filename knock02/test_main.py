from knock02.main import get_paid_order_ids

ORDERS1 = [
    {"id": 1, "amount": 500, "status": "paid"},
    {"id": 2, "amount": 1200, "status": "pending"},
    {"id": 3, "amount": 3000, "status": "paid"},
    {"id": 4, "amount": 800, "status": "cancelled"},
]

ORDERS2 = []

ORDERS3 = [
    {"id": 1, "amount": 500, "status": "pending"},
    {"id": 2, "amount": 1200, "status": "pending"},
    {"id": 3, "amount": 3000, "status": "pending"},
    {"id": 4, "amount": 800, "status": "cancelled"},
]


def test_get_paid_order_ids1():
    assert get_paid_order_ids(ORDERS1) == [3, 1]


def test_get_paid_order_ids2():
    assert get_paid_order_ids(ORDERS2) == []


def test_get_paid_order_ids3():
    assert get_paid_order_ids(ORDERS3) == []
