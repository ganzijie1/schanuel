#!/usr/bin/env python3
"""Exact Padé identification for the two-coordinate Schur packet."""

from fractions import Fraction
from math import comb

import sympy as sp

x, y = sp.symbols("x y")


def entry(base, a, r):
    lower = Fraction(1, base)
    if r == 0:
        return sum(Fraction((-1)**k*comb(a, k))*(1-lower**k)/k
                   for k in range(1, a+1))
    return sum(Fraction((-1)**k*comb(a, k))
               *(1-lower**(r+k))/(r+k)
               for k in range(1, a+1))


def schur_approximant(base, size):
    core = sp.Matrix([[sp.Rational(entry(base, a, r))
                       for r in range(1, size+1)]
                      for a in range(1, size+1)])
    top = sp.Matrix([[sp.Rational((1-Fraction(1, base)**r)/r)
                      for r in range(1, size+1)]])
    left = sp.Matrix([sp.Rational(entry(base, a, 0))
                      for a in range(1, size+1)])
    return sp.factor((top*core.inv()*left)[0])


for size in range(1, 11):
    Q = sum(sp.binomial(size, k)**2*x**k for k in range(size+1))
    truncated = sp.series(
        Q.subs(x, 1+y)*sp.log(1+y), y, 0, size+1
    ).removeO()
    P = sp.expand(truncated.subs(y, x-1))
    residual = sp.series(
        Q.subs(x, 1+y)*sp.log(1+y)-P.subs(x, 1+y),
        y, 0, 2*size+1,
    ).removeO()
    assert residual == 0
    for base in (2, 3):
        assert schur_approximant(base, size) \
            == sp.factor(P.subs(x, base)/Q.subs(x, base))

print("note2312 Schur/diagonal-Pade identification verified")
