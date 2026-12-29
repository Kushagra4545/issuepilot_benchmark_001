from pricing import (
    calculate_subtotal,
    calculate_discount
)

from shipping import calculate_shipping


def calculate_total(items, discount_percentage=0):

    subtotal = calculate_subtotal(items)

    discount = calculate_discount(
        subtotal,
        discount_percentage
    )

    shipping = calculate_shipping(subtotal)

    return subtotal - discount + shipping