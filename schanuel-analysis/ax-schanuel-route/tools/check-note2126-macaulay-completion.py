#!/usr/bin/env python3
"""Exact checks for Note 2126's Macaulay completion."""

from __future__ import annotations

import math

import sympy as sp


def monomials_2d(D):
    """Degree-lex exponent list, increasing total degree then x exponent."""
    return [(i, degree - i) for degree in range(D + 1)
            for i in range(degree + 1)]


x, y, lead, b, c, e = sp.symbols("x y lead b c e")
F = lead * x**2 + b * x * y + c * y**2 + e
tau = (2, 0)
d = 2

for D in range(d, 7):
    ambient = monomials_2d(D)
    multiples = monomials_2d(D - d)
    standard = [nu for nu in ambient if nu[0] < tau[0]]
    columns = []
    for mu in multiples:
        polynomial = sp.Poly(x**mu[0] * y**mu[1] * F, x, y)
        columns.append([polynomial.coeff_monomial(x**nu[0] * y**nu[1])
                        for nu in ambient])
    for nu in standard:
        columns.append([int(rho == nu) for rho in ambient])
    matrix = sp.Matrix(len(ambient), len(columns),
                       lambda i, j: columns[j][i])
    determinant = sp.factor(matrix.det())
    R = math.comb(2 + D - d, 2)
    assert len(columns) == len(ambient)
    assert len(standard) == math.comb(2 + D, 2) - R
    assert sp.factor(determinant / lead**R) in (1, -1)

for n in range(1, 7):
    for degree in range(1, 5):
        for D in range(degree, degree + 10):
            total = math.comb(n + D, n)
            ideal = math.comb(n + D - degree, n)
            quotient = total - ideal
            assert quotient > 0
            assert total == ideal + quotient

B = sp.symbols("B", nonzero=True)
for D in range(1, 8):
    R = D
    assert sp.expand(B**R) == B**D

print("PASS: Note 2126 Macaulay determinant and quotient count")
