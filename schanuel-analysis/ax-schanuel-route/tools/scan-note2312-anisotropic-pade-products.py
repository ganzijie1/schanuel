#!/usr/bin/env python3
"""Primitive anisotropic product scan through order 30."""

from fractions import Fraction
from math import comb

import mpmath as mp
import sympy as sp

mp.mp.dps = 120
target = mp.log(2)*mp.log(3)


def entry(base, a, r):
    lower = Fraction(1, base)
    if r == 0:
        return sum(Fraction((-1)**k*comb(a, k))*(1-lower**k)/k
                   for k in range(1, a+1))
    return sum(Fraction((-1)**k*comb(a, k))
               *(1-lower**(r+k))/(r+k)
               for k in range(1, a+1))


def approximant(base, size):
    core = sp.Matrix([[sp.Rational(entry(base, a, r))
                       for r in range(1, size+1)]
                      for a in range(1, size+1)])
    top = sp.Matrix([[sp.Rational((1-Fraction(1, base)**r)/r)
                      for r in range(1, size+1)]])
    left = sp.Matrix([sp.Rational(entry(base, a, 0))
                      for a in range(1, size+1)])
    return sp.Rational((top*core.inv()*left)[0])


left = {m: approximant(2, m) for m in range(1, 31)}
right = {n: approximant(3, n) for n in range(1, 31)}
records = []
for m, alpha in left.items():
    for n, beta in right.items():
        rational = sp.Rational(alpha*beta)
        value = abs(mp.mpf(rational.q)*target-rational.p)
        records.append((value, m, n))

records.sort(key=lambda item: item[0])
for value, m, n in records[:12]:
    print((m, n), "log|L|=", mp.nstr(mp.log(value), 14))

