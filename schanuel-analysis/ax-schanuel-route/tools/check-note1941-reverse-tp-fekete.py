#!/usr/bin/env python3
"""Exact Fekete certificates for reverse TP at N=1,2."""

from fractions import Fraction
from math import comb, factorial

import sympy as sp


def target_matrix(n_scale):
    L, s = 59 * n_scale, 7 * n_scale
    g, h = 4 * n_scale, 2 * n_scale

    def rising(a, m):
        out = 1
        for i in range(m):
            out *= a + i
        return out

    def packet(r, k):
        return sum(comb(h, ell) * rising(r + L, k + ell)
                   for ell in range(h + 1))

    rows = []
    for k in range(g):
        row = []
        for j in range(g):
            if j == 0:
                value = sum(
                    Fraction((-1) ** (L - r) * factorial(r + s), r + L)
                    * packet(r, k)
                    for r in range(1, L + 1)
                )
            else:
                value = sum(
                    (-1) ** (L - r) * factorial(r + s + j - 1)
                    * packet(r, k)
                    for r in range(1, L + 1)
                )
            row.append(sp.Rational(value.numerator, value.denominator)
                       if isinstance(value, Fraction) else sp.Integer(value))
        rows.append(list(reversed(row)))
    return sp.Matrix(rows)


def fekete_certificate(matrix):
    n = matrix.rows
    assert matrix.cols == n
    for order in range(1, n + 1):
        # First order rows, every consecutive column window.
        for start in range(n - order + 1):
            minor = matrix[:order, start:start + order].det(method="domain-ge")
            assert minor > 0
        # First order columns, every consecutive row window.
        for start in range(n - order + 1):
            minor = matrix[start:start + order, :order].det(method="domain-ge")
            assert minor > 0


def audit():
    for n_scale in (1, 2):
        fekete_certificate(target_matrix(n_scale))


if __name__ == "__main__":
    audit()
    print("Note 1941 reverse-TP Fekete certificates: PASS")
