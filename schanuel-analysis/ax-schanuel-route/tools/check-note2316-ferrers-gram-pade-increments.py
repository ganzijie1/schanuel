#!/usr/bin/env python3
"""Check the exact Padé-increment decomposition of Ferrers Gram projections."""

from fractions import Fraction
from functools import lru_cache
from math import comb

import sympy as sp


def partitions(total, ceiling=None):
    if total == 0:
        yield ()
        return
    ceiling = total if ceiling is None else min(ceiling, total)
    for first in range(ceiling, 0, -1):
        for tail in partitions(total-first, first):
            yield (first,)+tail


@lru_cache(None)
def harmonic(index):
    return sum((Fraction(1, k) for k in range(1, index+1)), Fraction())


def pade_projection(base, order):
    if order == 0:
        return Fraction()
    denominator = sum(comb(order, k)**2*base**k for k in range(order+1))
    numerator = 2*sum(Fraction(comb(order, k)**2*base**k)
                      *(harmonic(k)-harmonic(order-k))
                      for k in range(order+1))
    return numerator/denominator


def increment(base, order):
    return pade_projection(base, order)-pade_projection(base, order-1)


def moment(base, exponent):
    return Fraction(1-Fraction(1, base)**exponent, exponent)


def direct_projection(shape):
    support = [(row, column)
               for row, width in enumerate(shape, start=1)
               for column in range(1, width+1)]
    core = sp.Matrix([
        [sp.Rational(moment(2, a+c)*moment(3, b+d))
         for c, d in support]
        for a, b in support
    ])
    vector = sp.Matrix([
        sp.Rational(moment(2, a)*moment(3, b)) for a, b in support
    ])
    return sp.Rational((vector.T*core.inv()*vector)[0])


for base in (2, 3):
    assert all(increment(base, order) > 0 for order in range(1, 13))

for size in range(1, 9):
    for shape in partitions(size):
        decomposed = sum(
            (increment(2, row)*increment(3, column)
             for row, width in enumerate(shape, start=1)
             for column in range(1, width+1)),
            Fraction(),
        )
        assert direct_projection(shape) == sp.Rational(decomposed)

print("note2316 Ferrers Gram projections equal exact Pade-increment sums")
