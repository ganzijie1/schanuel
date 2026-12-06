#!/usr/bin/env python3
"""Exact recurrence and bordered-beta checks for Note 2171."""

from __future__ import annotations

from fractions import Fraction
from math import comb

import sympy as sp

S = sp.symbols("S")


def scaled_tail(q: int, n: int) -> sp.Expr:
    return (q**(2*n+1)*S
            - sum(sp.Rational(2*q**(2*(n-r)), 2*r+1) for r in range(n)))


def filtered(q: int, n: int, h: int) -> sp.Expr:
    return sp.expand(sum((-1)**a*comb(h, a)*scaled_tail(q, n+a)
                         for a in range(h+1)))


def beta_moment(n: int, h: int) -> sp.Rational:
    return sp.factorial(2*n)*sp.factorial(h)*4**(h+1)*sp.factorial(n+h+1) / (
        sp.factorial(n)*sp.factorial(2*n+2*h+2)
    )


for q in (2, 3, 4):
    for h in range(5):
        for n in range(1, 8):
            form = filtered(q, n, h)
            assert sp.Poly(form, S).coeff_monomial(S) == q**(2*n+1)*(1-q*q)**h
            recurrence = sp.expand(filtered(q, n+1, h)-q*q*form)
            assert sp.simplify(recurrence + q*q*beta_moment(n, h)) == 0

        for m in range(2, 6):
            n = 2
            original = sp.Matrix(m, m,
                lambda i, j: filtered(q, n+i+j, h))
            transformed = original.copy()
            for i in range(m-1, 0, -1):
                transformed[i, :] = transformed[i, :] - q*q*transformed[i-1, :]
            expected = sp.Matrix(m, m, lambda i, j:
                filtered(q, n+j, h) if i == 0
                else -q*q*beta_moment(n+i-1+j, h))
            assert transformed == expected
            determinant = sp.Poly(sp.expand(original.det()), S)
            assert determinant.degree() == 1

            r = m-1
            beta_matrix = sp.Matrix(r, r,
                lambda i, j: beta_moment(n+i+j, h))
            product = sp.Integer(1)
            for j in range(r):
                product *= (sp.factorial(j)
                    * sp.gamma(sp.Rational(2*n+1, 2)+j)
                    * sp.gamma(h+1+j)
                    / sp.gamma(sp.Rational(2*n+1, 2)+h+r+j))
            assert sp.simplify(beta_matrix.det()-product) == 0

print("PASS: Cayley recurrence, rank-one pencil, row border, and beta determinant")
