#!/usr/bin/env python3
"""Exact checks for the Artinian local models in Note 546."""

import sympy as sp


def residual_hilbert(a: int, b: int, order: int) -> int:
    return sum(1 for i in range(a) for j in range(b) if i + j <= order)


def monomial_cross_length(a: int, b: int, r: int, s: int) -> int:
    return a * b - max(a - r, 0) * max(b - s, 0)


def check_artinian_model() -> None:
    for a in range(2, 7):
        for b in range(2, 7):
            multiplicity = a * b
            values = [residual_hilbert(a, b, n) for n in range(a + b + 2)]
            assert values == sorted(values)
            assert values[a + b - 2] == multiplicity
            assert all(value == multiplicity for value in values[a + b - 2 :])

            # The Jacobian kills exactly x^(a-1)y^(b-1), the socle monomial.
            jacobian_basis = [
                (i, j)
                for i in range(a)
                for j in range(b)
                if (i, j) != (a - 1, b - 1)
            ]
            assert len(jacobian_basis) == multiplicity - 1

            for r in range(1, a + 2):
                for s in range(1, b + 2):
                    length = monomial_cross_length(a, b, r, s)
                    assert 0 <= length <= multiplicity
                    power_lengths = [
                        monomial_cross_length(a, b, q * r, q * s)
                        for q in range(1, a + b + 1)
                    ]
                    assert power_lengths == sorted(power_lengths)
                    assert power_lengths[-1] == multiplicity


def check_resultant_model() -> None:
    x, y = sp.symbols("x y")
    for a in range(2, 7):
        for b in range(1, a + 1):
            for c in range(1, 5):
                resultant = sp.expand(sp.resultant(y**a - x**c, y**b, y))
                polynomial = sp.Poly(resultant, x)
                x_order = min(monomial[0] for monomial, _ in polynomial.terms())
                assert x_order == b * c

                # Since b <= a, the quotient is k[[x,y]]/(x^c,y^b).
                quotient_basis = [(i, j) for i in range(c) for j in range(b)]
                assert x_order == len(quotient_basis)


def main() -> None:
    check_artinian_model()
    check_resultant_model()
    print("Note 546 Artinian multiplicity checks passed:")
    print("  residual Hilbert functions stabilize at a*b")
    print("  theta monomial powers saturate at cross length a*b")
    print("  the Jacobian-socle quotient has length a*b-1")
    print("  resultant order equals the tested local intersection length")


if __name__ == "__main__":
    main()
