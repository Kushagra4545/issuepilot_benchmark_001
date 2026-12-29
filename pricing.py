def calculate_subtotal(items):

    return sum(
        item["price"] * item["quantity"]
        for item in items
    )


def calculate_discount(subtotal, percentage):

    return subtotal * percentage