#!/usr/bin/env python3
"""Exact BCDD formula and content transfer checks for Note 2172."""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial, gcd, prod

import sympy as sp

S = sp.symbols("S")


def odd_lcm(k: int) -> int:
    answer = 1
    for value in range(1, 2*k, 2):
        answer = answer*value//gcd(answer, value)
    return answer


def tail(q: int, n: int) -> sp.Expr:
    return (q**(2*n+1)*S
            - sum(sp.Rational(2*q**(2*(n-a)), 2*a+1) for a in range(n)))


for q in (2, 3, 4):
    for m in range(2, 8):
        r = m-1
        for n in (1, m, 2*m):
            deltas = [odd_lcm(n+m-1+j) for j in range(m)]
            lower = sp.Matrix(r, m, lambda i, j:
                -sp.Rational(2*q*q*deltas[j], 2*(n+i+j)+1))
            assert all(value.is_Integer for value in lower)

            minors = []
            for s in range(m):
                columns = [j for j in range(m) if j != s]
                direct = abs(int(lower[:, columns].det()))
                numerator = ((2*q*q)**r
                    * prod(deltas[j] for j in columns)
                    * 2**(r*(r-1))
                    * prod(factorial(a) for a in range(1, r))
                    * prod(factorial(a) for a in range(1, m)))
                denominator = (factorial(s)*factorial(m-1-s)
                    * prod(2*(n+i+j)+1 for i in range(r) for j in columns))
                assert numerator % denominator == 0
                formula = numerator//denominator
                assert direct == formula
                minors.append(direct)

            divisor = 0
            for value in minors:
                divisor = gcd(divisor, value)

            cleared = sp.Matrix(m, m, lambda i, j:
                sp.expand(deltas[j]*tail(q, n+i+j)))
            determinant = sp.Poly(sp.expand(cleared.det()), S)
            assert determinant.degree() == 1
            assert all(int(coefficient) % divisor == 0
                       for coefficient in determinant.all_coeffs())

print("PASS: explicit Cauchy minors, determinantal divisor, and border-content transfer")
