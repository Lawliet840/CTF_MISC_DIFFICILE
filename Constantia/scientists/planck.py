from decimal import Decimal

_ERR = [Decimal("-6e-4")]

def compute():
    h = Decimal("6.62607015e-34")

    t = h
    for e in _ERR:
        t += h*e

    return (t + 0) * 1
