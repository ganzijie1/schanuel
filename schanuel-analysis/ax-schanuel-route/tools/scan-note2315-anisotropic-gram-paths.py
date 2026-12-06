#!/usr/bin/env python3
"""Exact primitive scan for anisotropic paths in the rational Gram packet."""

from fractions import Fraction
from math import ceil, comb, gcd

import mpmath as mp
import sympy as sp

mp.mp.dps = 80
maximum = 10
target = mp.log(2)*mp.log(3)


def border(base, exponent):
    lower = Fraction(1, base)
    return sum(Fraction((-1)**(k+1)*comb(exponent, k))
               *(1-lower**k)/k for k in range(1, exponent+1))


def gram_one(base, left, right):
    lower = Fraction(1, base)
    return sum(Fraction((-1)**(a+b)*comb(left, a)*comb(right, b))
               *(1-lower**(a+b))/(a+b)
               for a in range(1, left+1) for b in range(1, right+1))


def slope_path(numerator, denominator):
    return [(i, max(1, ceil(numerator*i/denominator)))
            for i in range(1, maximum+1)]


paths = {
    "1:3": slope_path(1, 3),
    "1:2": slope_path(1, 2),
    "2:3": slope_path(2, 3),
    "1:1": slope_path(1, 1),
    "3:2": slope_path(3, 2),
    "2:1": slope_path(2, 1),
    "3:1": slope_path(3, 1),
}


def primitive_log(path, size):
    selected = path[:size]
    core = sp.Matrix([
        [sp.Rational(gram_one(2, ai, aj)*gram_one(3, bi, bj))
         for aj, bj in selected]
        for ai, bi in selected
    ])
    vector = sp.Matrix([
        sp.Rational(border(2, ai)*border(3, bi)) for ai, bi in selected
    ])
    rational = sp.Rational((vector.T*core.inv()*vector)[0])
    # rational is already reduced, but retain the explicit primitive audit.
    common = gcd(int(rational.p), int(rational.q))
    assert common == 1
    value = abs(mp.mpf(rational.q)*target-mp.mpf(rational.p))
    return mp.log(value)


print("size", *paths)
for size in range(1, maximum+1):
    values = [primitive_log(path, size) for path in paths.values()]
    print(size, *(mp.nstr(value, 12) for value in values))

