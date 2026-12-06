"""Hasse-jet pullback audit for Note 862."""

import sympy as sp


a = sp.symbols("a")


def hasse_at_zero(poly, order):
    return sp.expand(poly).coeff(a, order)


def main() -> None:
    for p in (5, 7, 11, 13):
        coefficients = sp.symbols(f"u0:{5}")
        source = sum(coefficients[n] * a**n for n in range(5))
        pullback = sp.expand(source.subs(a, a**p))

        for order in range(1, p):
            assert hasse_at_zero(pullback, order) == 0
        assert hasse_at_zero(pullback, p) == coefficients[1]

        ordinary = sp.diff(pullback, a, p).subs(a, 0)
        assert ordinary == sp.factorial(p) * coefficients[1]
        assert ordinary / sp.factorial(p) == coefficients[1]

    print("ramified Frobenius jet gap has no divided Smith gain: passed")


if __name__ == "__main__":
    main()
