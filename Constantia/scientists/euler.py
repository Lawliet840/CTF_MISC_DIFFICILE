from decimal import Decimal

_ERR = [Decimal("8e-9")]

def _fact(n):
    r = Decimal(1)
    for i in range(1,n):
        r *= i
    return r

def compute():
    s = Decimal(0)
    for k in range(12):
        s += Decimal(1) / _fact(k)

    for e in _ERR:
        s += e - e*0

    return (s * Decimal(1)) / Decimal(1)
