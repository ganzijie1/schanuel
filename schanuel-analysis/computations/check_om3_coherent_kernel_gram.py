from fractions import Fraction
from math import factorial


def coefficient_formula(m, k, a, h, y):
    total = Fraction(0)
    for r in range(min(a, k) + 1):
        total += (
            Fraction(h ** (k - r), factorial(k - r))
            * Fraction((m * y) ** (a - r), factorial(a - r))
            / factorial(r)
        )
    return total


def derivative_polynomial(m, k, a, h, y):
    # The common exponential factor exp(m*y*h) is removed on both sides.
    total = Fraction(0)
    for r in range(min(a, k) + 1):
        total += (
            Fraction(factorial(k), factorial(k - r))
            * h ** (k - r)
            * (m * y) ** (a - r)
            * Fraction(factorial(a), factorial(r) * factorial(a - r))
        )
    return total / (factorial(a) * factorial(k))


def gram_direct(B, J, a, h, ap, hp, y):
    # Exponential factors are represented by a formal exponent e.
    out = {}
    for m in range(B + 1):
        e = m * y * (h + hp)
        value = sum(
            coefficient_formula(m, k, a, h, y)
            * coefficient_formula(m, k, ap, hp, y)
            for k in range(J + 1)
        )
        out[e] = out.get(e, Fraction(0)) + value
    return out


def gram_kernel(B, J, a, h, ap, hp, y):
    # Extract t^a s^ap in the two factors of (2.1), retaining exp(e) formally.
    out = {}
    for m in range(B + 1):
        e = m * y * (h + hp)
        value = Fraction(0)
        for k in range(J + 1):
            left = sum(
                Fraction(h ** (k - r), factorial(r) * factorial(k - r))
                * Fraction((m * y) ** (a - r), factorial(a - r))
                for r in range(min(a, k) + 1)
            )
            right = sum(
                Fraction(hp ** (k - r), factorial(r) * factorial(k - r))
                * Fraction((m * y) ** (ap - r), factorial(ap - r))
                for r in range(min(ap, k) + 1)
            )
            value += left * right
        out[e] = out.get(e, Fraction(0)) + value
    return out


def main():
    y = 2
    for m in range(4):
        for k in range(6):
            for a in range(5):
                for h in range(4):
                    assert coefficient_formula(m, k, a, h, y) == derivative_polynomial(
                        m, k, a, h, y
                    )

    for B in range(1, 4):
        for J in range(1, 5):
            for a in range(3):
                for ap in range(3):
                    for h in range(B + 1):
                        for hp in range(B + 1):
                            assert gram_direct(B, J, a, h, ap, hp, y) == gram_kernel(
                                B, J, a, h, ap, hp, y
                            )

    print("PASS: coherent coefficient and rectangular Gram identities")


if __name__ == "__main__":
    main()
