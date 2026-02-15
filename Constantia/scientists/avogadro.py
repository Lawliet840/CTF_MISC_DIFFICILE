from decimal import Decimal

_ERR = [Decimal("2e-7")]

def compute():
    na = Decimal("6.02214076e23")

    x = na
    for e in _ERR:
        x = x + na*e - na*e*0

    return x
