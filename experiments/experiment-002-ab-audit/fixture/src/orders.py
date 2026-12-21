def total_price(items, discounts=[]):
    total = sum(items)
    for d in discounts:
        total -= d
    return total

def average_price(items):
    return sum(items) / len(items)
