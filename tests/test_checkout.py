from checkout import calculate_total


def test_normal_order():

    items = [
        {"price": 20, "quantity": 2}
    ]

    assert calculate_total(items) == 50


def test_discount():

    items = [
        {"price": 50, "quantity": 1}
    ]

    assert calculate_total(items, 10) == 55


def test_free_shipping_boundary():

    items = [
        {"price": 100, "quantity": 1}
    ]

    assert calculate_total(items) == 100


def test_large_order():

    items = [
        {"price": 200, "quantity": 1}
    ]

    assert calculate_total(items) == 200