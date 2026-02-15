from decimal import Decimal
import builtins

_KEY = 37

def _d(s):
    return "".join(chr(ord(c) ^ _KEY) for c in s)

def build(blob):
    ns = {"Decimal": Decimal}
    exec(_d(blob), ns)
    return ns["f"]
