#!/usr/bin/env python3
"""Exact checks for adjacent-logarithm product moment kernels."""

from __future__ import annotations

from fractions import Fraction
from math import gcd

import mpmath as mp
import sympy as sp

u, t = sp.symbols("u t")


def lcm_upto(n: int) -> int:
    answer = 1
    for j in range(1, n + 1):
        answer = answer * j // gcd(answer, j)
    return answer


def linear_form(c0: int, k: int) -> tuple[int, Fraction]:
    c = sp.Integer(c0)
    polynomial = sp.Poly((u-c)**k * (c+1-u)**k, u)
    A = 0
    B = sp.Rational(0)
    for (degree,), coefficient in polynomial.terms():
        exponent = degree-k-1
        if exponent == -1:
            A += coefficient
        else:
            B += coefficient * ((c+1)**(exponent+1)-c**(exponent+1)) / (exponent+1)
    B = sp.factor(B)
    assert A.is_Integer and (lcm_upto(k)*B).is_Integer
    return int(A), Fraction(int(sp.numer(B)), int(sp.denom(B)))


for c0 in range(1, 7):
    c = sp.Integer(c0)
    C = c*(c+1)
    for k in range(1, 11):
        polynomial = sp.Poly((u-c)**k * (c+1-u)**k, u)
        for q in range(k+1):
            left = polynomial.coeff_monomial(u**(k-q))
            right = C**q * polynomial.coeff_monomial(u**(k+q))
            assert left == right
        linear_form(c0, k)

        phi = t*(1-t)/(c+t)
        critical = sp.sqrt(c*(c+1))-c
        rho = (sp.sqrt(c+1)-sp.sqrt(c))**2
        assert sp.simplify(sp.diff(phi, t).subs(t, critical)) == 0
        assert sp.simplify(phi.subs(t, critical)-rho) == 0

mp.mp.dps = 150
for centers in ((1,), (2,), (1, 2), (1, 1, 2)):
    ell = len(centers)
    for m in range(1, 5):
        n = m+1
        matrix = mp.matrix(m)
        for i in range(m):
            for j in range(m):
                k = n+i+j
                value = mp.mpf(1)
                for c in centers:
                    A, B = linear_form(c, k)
                    value *= (mp.mpf(A)*mp.log(mp.mpf(c+1)/c)
                              + mp.mpf(B.numerator)/B.denominator)
                matrix[i, j] = value
        determinant = mp.det(matrix)
        assert determinant > 0

        mass = mp.mpf(1)
        radius = mp.mpf(1)
        for c in centers:
            mass *= mp.log(mp.mpf(c+1)/c)
            radius *= (mp.sqrt(c+1)-mp.sqrt(c))**2
        bound = mass**m/mp.factorial(m) * radius**(m*n+m*(m-1))
        assert determinant <= bound*(1+mp.mpf("1e-100"))

print("PASS: reciprocal divisibility, adjacent-log denominators, and product-moment bounds")
