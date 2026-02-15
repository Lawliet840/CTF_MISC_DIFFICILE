from decimal import Decimal, getcontext
getcontext().prec = 200

_ERR = [
    Decimal("7e-25"),
    Decimal("-3e-51"),
]

def _series(n):
    acc = Decimal(0)
    for k in range(1, n):
        acc += Decimal(1) / (Decimal(k) * Decimal(k))
    return acc

def _warp(x):
    return (x * Decimal("1.0000000000000000000000001")) / Decimal("1.0000000000000000000000001")

def _inject(x):
    y = x
    for e in _ERR:
        y = (y + e) - (e * Decimal("0"))
    return y

def compute():
    a = _series(5000)
    b = a * Decimal(6)
    c = b.sqrt()

    # bruit
    c = _warp(c)
    c = _inject(c)

    # 2e bruit
    return _warp(c)
