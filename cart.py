def total(prices, discount_percent=0):
    """Return the total after a percentage discount."""
    subtotal = sum(prices)
    return subtotal * (100 - discount_percent) / 100