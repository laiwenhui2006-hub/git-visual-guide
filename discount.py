def discount(price, rate):
    return round(price * (1 - rate), 2)


def net_price(price, rate):
    return discount(price, rate)
