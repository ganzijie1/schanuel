#!/usr/bin/env python3
"""Primitive Schur-form scan for the two-coordinate Gram packet."""

from fractions import Fraction
from math import comb

import mpmath as mp
import sympy as sp

mp.mp.dps = 100
maximum = 18
target = mp.log(2)*mp.log(3)


def border(base, i):
    lower = Fraction(1, base)
    return sum(Fraction((-1)**(k+1)*comb(i, k))*(1-lower**k)/k
               for k in range(1, i+1))


def gram_one(base, i, j):
    lower = Fraction(1, base)
    return sum(Fraction((-1)**(a+b)*comb(i, a)*comb(j, b))
               *(1-lower**(a+b))/(a+b)
               for a in range(1, i+1) for b in range(1, j+1))


borders = {base: {i: border(base, i) for i in range(1, maximum+1)}
           for base in (2, 3)}
grams = {base: {(i, j): gram_one(base, i, j)
                for i in range(1, maximum+1)
                for j in range(1, maximum+1)}
         for base in (2, 3)}

for size in range(1, maximum+1):
    core = sp.Matrix([
        [sp.Rational(grams[2][i, j]*grams[3][i, j])
         for j in range(1, size+1)]
        for i in range(1, size+1)
    ])
    vector = sp.Matrix([
        sp.Rational(borders[2][i]*borders[3][i])
        for i in range(1, size+1)
    ])
    rational = sp.Rational((vector.T*core.inv()*vector)[0])
    value = abs(mp.mpf(rational.q)*target-rational.p)
    error = abs(target-mp.mpf(rational.p)/rational.q)
    print(size, "log|L|=", mp.nstr(mp.log(value), 14),
          "root-error=", mp.nstr(error, 12))

