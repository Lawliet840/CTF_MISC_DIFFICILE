from decimal import Decimal

def compute():
    s = Decimal(0)
    for k in range(10000):
        sign = Decimal(-1) if k % 2 else Decimal(1)
        denom = Decimal(2 * k + 1) ** 2
        s += sign / denom
    return s
