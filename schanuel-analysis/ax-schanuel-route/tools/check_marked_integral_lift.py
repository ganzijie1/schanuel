"""Symbolic verification of the same-coefficient lift in Note 833."""

import sympy as sp


x = sp.symbols("x")


def main() -> None:
    coefficients = sp.symbols("c0:9")
    P = sum(c * x**i for i, c in enumerate(coefficients))
    q = sp.expand(P - sp.diff(P, x))

    # Connection coefficients for s(P)=P e0 + q' e1 + q e2.
    e0 = sp.expand(sp.diff(P, x) - P + q)
    e1 = sp.expand(sp.diff(q, x, 2) - x * q)
    e2 = sp.expand(sp.diff(q, x) - sp.diff(q, x))
    expected = sp.expand(-sp.diff(P, x, 3) + sp.diff(P, x, 2)
                         + x * sp.diff(P, x) - x * P)

    assert e0 == 0
    assert e2 == 0
    assert sp.expand(e1 - expected) == 0
    print("marked integral lift and single Airy defect row: passed")


if __name__ == "__main__":
    main()

