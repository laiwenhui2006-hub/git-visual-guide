TAX_RATE = 0.06


def subtotal(items):
    return sum(price * qty for price, qty in items)


def total(items):
    return round(subtotal(items) * (1 - TAX_RATE), 2)
