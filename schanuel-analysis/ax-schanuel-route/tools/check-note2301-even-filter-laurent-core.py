#!/usr/bin/env python3
"""Exact audits for the even-filter Laurent core in Note 2301."""

from fractions import Fraction
from math import comb

import sympy as sp

u, x = sp.symbols("u x", positive=True)


def T(index, variable=u):
    return sp.chebyshevt(abs(index), variable)


# Closed even-difference identity.
for ell in range(1, 7):
    q = 2 * ell
    for a in range(-10, 11):
        lhs = sp.expand(sum(
            (-1)**j * comb(q, j) * T(a-j) for j in range(q+1)
        ))
        rhs = sp.expand(2**ell * (u-1)**ell * T(a-ell))
        assert sp.expand(lhs-rhs) == 0


def integral_of_poly(poly):
    P = sp.Poly(sp.expand(poly), x)
    return sum(
        sp.Rational(coefficient, power[0] + 1)
        for power, coefficient in P.terms()
    )


# Exact rational core determinants and the Andreief sign in representative
# proportional parameters.  The proof in the note is all-order; this is an
# independent exact arithmetic audit.
for ell in range(1, 4):
    q = 2 * ell
    for size in range(1, 7):
        C = size + q + 3
        h = 1
        envelope = (1-x)**h * x**(C-1)
        weight = 4 * x**2 * (1-x**4)**2 * envelope**2
        matrix = []
        for r in range(size):
            row = []
            for k in range(size):
                filtered = (2**ell * (1/x-1)**ell
                            * T(r-k-ell, 1/x))
                row.append(integral_of_poly(weight * filtered))
            matrix.append(row)
        determinant = sp.factor(sp.Matrix(matrix).det())
        assert determinant != 0
        expected_sign = -1 if size*(size-1)//2 % 2 else 1
        assert sp.sign(determinant) == expected_sign


# A delta label in the raw first column remains a delta label after the
# one-sided redundant-column convolution.
for ell in range(1, 5):
    q = 2 * ell
    for n in range(2, 8):
        beta = [1] + [0] * (n+q-1)
        filtered_beta = [
            sum((-1)**j * comb(q, j) * beta[k+j]
                for j in range(q+1))
            for k in range(n)
        ]
        assert filtered_beta == [1] + [0] * (n-1)

print("note2301 even-filter identity, exact core signs, and delta border verified")
