from decimal import Decimal, getcontext
getcontext().prec = 200

from scientists import newton, euler, planck, avogadro, gauss

def main():
    pi = newton.compute()
    e = euler.compute()
    h = planck.compute()
    na = avogadro.compute()
    g = gauss.compute()

    result = (pi * e) / (h * na) * (g / g)

    print("Result:", result)

    if abs(result - Decimal(1)) < Decimal("1e-40"):
        print("NHK22{constantia_}")
    else:
        print("Invariant violation")

if __name__ == "__main__":
    main()
