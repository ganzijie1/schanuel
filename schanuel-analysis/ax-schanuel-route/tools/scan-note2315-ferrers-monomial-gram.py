#!/usr/bin/env python3
"""Enumerate small Ferrers monomial Gram packets and audit primitive forms."""

from fractions import Fraction
from functools import lru_cache

import mpmath as mp
import sympy as sp

mp.mp.dps = 80
maximum = 15
target = mp.log(2)*mp.log(3)


def partitions(total, ceiling=None):
    if total == 0:
        yield ()
        return
    if ceiling is None or ceiling > total:
        ceiling = total
    for first in range(ceiling, 0, -1):
        for tail in partitions(total-first, first):
            yield (first,)+tail


@lru_cache(None)
def moment(base, exponent):
    assert exponent > 0
    return Fraction(1-Fraction(1, base)**exponent, exponent)


def cells(shape):
    return [(row, column)
            for row, width in enumerate(shape, start=1)
            for column in range(1, width+1)]


def primitive_log(shape):
    support = cells(shape)
    core = sp.Matrix([
        [sp.Rational(moment(2, a+c)*moment(3, b+d))
         for c, d in support]
        for a, b in support
    ])
    vector = sp.Matrix([
        sp.Rational(moment(2, a)*moment(3, b)) for a, b in support
    ])
    assert core.det() > 0
    rational = sp.Rational((vector.T*core.inv()*vector)[0])
    value = abs(mp.mpf(rational.q)*target-mp.mpf(rational.p))
    return mp.log(value), rational


print("size best-shape log|Q*c-P| denominator-digits")
for size in range(1, maximum+1):
    records = [(primitive_log(shape), shape) for shape in partitions(size)]
    (value, rational), shape = min(records, key=lambda record: record[0][0])
    print(size, shape, mp.nstr(value, 14), len(str(rational.q)))
