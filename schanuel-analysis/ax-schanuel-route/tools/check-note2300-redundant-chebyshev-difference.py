#!/usr/bin/env python3
"""Exact finite-difference and saturation checks for Note 2300."""

from math import comb, gcd

import sympy as sp

u = sp.symbols("u")


def T(index):
    return sp.chebyshevt(abs(index), u)


for q in range(1, 9):
    ell = (q + 1) // 2
    for a in range(-10, 11):
        filtered = sp.expand(sum(
            (-1)**j * comb(q, j) * T(a-j) for j in range(q+1)
        ))
        quotient, remainder = sp.div(filtered, (u-1)**ell, domain=sp.QQ)
        assert remainder == 0
        assert quotient.subs(u, 1) != 0
        expected = (2**ell if q % 2 == 0
                    else 2**(ell-1) * (2*a-q))
        assert quotient.subs(u, 1) == expected

        # A binomial boundary label survives the same filter with unit size.
        boundary = sum(
            (-1)**j * comb(q, j) * sp.binomial(a+j, q)
            for j in range(q+1)
        )
        assert sp.simplify(boundary - (-1)**q) == 0


# The rectangular convolution is saturated: its first n rows already contain
# a unit triangular maximal minor.  We additionally compute the gcd of every
# maximal minor in small dimensions.
for n in range(1, 6):
    for q in range(1, 5):
        convolution = sp.zeros(n+q, n)
        for k in range(n):
            for j in range(q+1):
                convolution[k+j, k] = (-1)**j * comb(q, j)
        assert convolution[:n, :].det() == 1
        minors_gcd = 0
        from itertools import combinations
        for rows in combinations(range(n+q), n):
            value = int(convolution[list(rows), :].det())
            minors_gcd = gcd(minors_gcd, abs(value))
        assert minors_gcd == 1

print("note2300 endpoint order, unit border, and saturated convolution verified")
