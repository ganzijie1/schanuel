#!/usr/bin/env python3
"""Exact bounded primitive scan for Muntz/Ferrers row exponents."""

from fractions import Fraction
from itertools import combinations
from math import comb, gcd

import mpmath as mp
import sympy as sp

mp.mp.dps = 60
target = mp.log(2)*mp.log(3)


def one_moment(base, k):
    return Fraction(base**k-1, k*base**k)


def moment(k):
    if k == 0:
        return sp.Rational(0)
    value = one_moment(2, k)*one_moment(3, k)
    return sp.Rational(value.numerator, value.denominator)


def primitive_value(exponents):
    size = len(exponents)
    rational = sp.Matrix([
        [sum((-1)**t*comb(a, t)*moment(j+t) for t in range(a+1))
         for j in range(size)] for a in exponents
    ])
    coefficient = rational.copy()
    for row in range(size):
        coefficient[row, 0] = 1
    A, B = sp.Rational(coefficient.det()), sp.Rational(rational.det())
    denominator = sp.ilcm(int(A.q), int(B.q))
    Ai, Bi = int(A*denominator), int(B*denominator)
    content = gcd(abs(Ai), abs(Bi))
    Ai, Bi = Ai//content, Bi//content
    return abs(mp.mpf(Ai)*target+Bi)


for size, maximum in ((3, 14), (4, 12), (5, 10), (6, 9)):
    records = []
    for tail in combinations(range(1, maximum+1), size-1):
        exponents = (0,)+tail
        records.append((primitive_value(exponents), exponents))
    records.sort(key=lambda item: item[0])
    print("size", size, "tested", len(records),
          "best", records[0][1],
          "log|L|", mp.nstr(mp.log(records[0][0]), 12))

