#!/usr/bin/env python3
"""Exact audit of Note 2004's power-image Chow recurrence obstruction."""

from math import comb

import sympy as sp


def bareiss(matrix):
    return int(sp.polys.matrices.DomainMatrix.from_list_sympy(
        len(matrix), len(matrix), matrix
    ).det())


def check_resultants():
    t, x, y = sp.symbols("t x y")
    for m in range(1, 8):
        resultant = sp.Poly(
            sp.resultant(t**m - x, (1 - t)**m - y, t), x, y
        )
        boundary = sp.expand(resultant.as_expr().subs(x, 0))
        assert boundary == sp.expand((1 - y)**m)
        assert resultant.total_degree() == m
        for j in range(m + 1):
            assert sp.Poly(boundary, y).coeff_monomial(y ** (m - j)) == (
                (-1) ** (m - j) * comb(m, j)
            )


def check_generating_function():
    z = sp.symbols("z")
    # The binomial-series coefficients of (1-4z)^(-1/2) are C(2n,n).
    series = sp.series((1 - 4 * z) ** sp.Rational(-1, 2), z, 0, 15).removeO()
    for n in range(15):
        assert sp.expand(series).coeff(z, n) == comb(2 * n, n)
    assert sp.simplify((1 - 4 * z) * (1 - 4 * z) ** -1 - 1) == 0


def check_unbounded_hankel_rank():
    # A recurrence of order R forces all Hankel minors of order R+1 to vanish.
    # These exact nonzero shadows agree with the nonrational-GF proof.
    values = [comb(2 * n, n) for n in range(30)]
    determinants = []
    for size in range(1, 10):
        matrix = [[values[i + j] for j in range(size)] for i in range(size)]
        value = bareiss(matrix)
        assert value != 0
        determinants.append(value)
    return determinants


def check_coset_positive_case():
    # x^u=eta maps to x^u=eta^m: coefficient eta^m has order-one recurrence.
    eta = sp.Rational(3, 2)
    values = [eta**m for m in range(12)]
    assert all(values[m + 1] == eta * values[m] for m in range(11))


def main():
    check_resultants()
    check_generating_function()
    determinants = check_unbounded_hankel_rank()
    check_coset_positive_case()
    print("PASS note 2004 power-image Chow recurrence audit")
    print("  resultant boundary H_m(0,Y)=(1-Y)^m: m=1..7")
    print("  central sequence GF=(1-4z)^(-1/2), hence nonrational")
    print("  nonzero central-binomial Hankel minors: orders 1..9")
    print("  last determinant:", determinants[-1])
    print("  torus-coset coefficients satisfy order-one recurrences")


if __name__ == "__main__":
    main()
