#!/usr/bin/env python3
"""Exact checks for Note 2168's symmetric-resolvent Hankel theorem."""

from __future__ import annotations

from fractions import Fraction
from math import gcd, log, sqrt

import mpmath as mp
import sympy as sp

u, S = sp.symbols("u S")


def lcm_upto(n: int) -> int:
    answer = 1
    for j in range(1, n + 1):
        answer = answer * j // gcd(answer, j)
    return answer


def linear_form(n: int) -> tuple[int, Fraction]:
    numerator = sp.Poly((u - 1)**n * (2 - u)**n, u)
    terms = {degree[0] - n - 1: int(coefficient)
             for degree, coefficient in numerator.terms()}
    A = terms.get(-1, 0)
    B = Fraction(0)
    for exponent, coefficient in terms.items():
        if exponent == -1:
            continue
        B += coefficient * (Fraction(2)**(exponent + 1) - 1) / (exponent + 1)
    assert (B * lcm_upto(n)).denominator == 1
    return A, B


mp.mp.dps = 300
rho = (mp.sqrt(2) - 1)**2

for ell in range(1, 4):
    for m in range(1, 5):
        for n in range(1, 5):
            matrix = []
            numeric = mp.matrix(m)
            clearing = 1
            for j in range(m):
                delta = lcm_upto(n + m - 1 + j)**ell
                clearing *= delta
                column = []
                for i in range(m):
                    A, B = linear_form(n + i + j)
                    entry = (sp.Integer(A)*S + sp.Rational(B.numerator, B.denominator))**ell
                    cleared = sp.expand(delta * entry)
                    assert sp.Poly(cleared, S).domain == sp.ZZ
                    column.append(cleared)
                    value = mp.mpf(A)*mp.log(2) + mp.mpf(B.numerator)/B.denominator
                    numeric[i, j] = value**ell
                matrix.append(column)

            # matrix was collected by columns.
            integral_matrix = sp.Matrix(m, m, lambda i, j: matrix[j][i])
            polynomial = sp.Poly(sp.expand(integral_matrix.det()), S)
            assert polynomial.domain == sp.ZZ
            assert polynomial.degree() <= ell*m

            determinant = mp.det(numeric)
            assert determinant > 0
            bound = ((mp.log(2)**(ell*m) / mp.factorial(m))
                     * rho**(ell*(m*n + m*(m-1))))
            assert determinant <= bound * (1 + mp.mpf("1e-80"))
            value = mp.polyval([mp.mpf(c) for c in polynomial.all_coeffs()], mp.log(2))
            assert mp.almosteq(value, clearing*determinant, rel_eps=mp.mpf("1e-150"))

s = log(1 + sqrt(2))
assert 2*s - 1.5 > 0.262
for lam in (0, 0.25, 1, 4, 20):
    margin = 2*s*(lam + 1) - (lam + 1.5)
    assert margin > 0

print("PASS: integral Hankel pencils, positive Andreief moments, and strict all-place margin")
print("minimum normalized margin =", 2*s - 1.5)
