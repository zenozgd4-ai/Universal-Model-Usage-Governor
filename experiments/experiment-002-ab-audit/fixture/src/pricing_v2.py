# duplicated logic from pricing.py
def apply_discount(price, pct):
    return price - price * pct / 100

def apply_tax(price, pct):
    return price + price * pct / 100
