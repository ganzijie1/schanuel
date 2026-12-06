#!/usr/bin/env python3
"""Exact bounded scan of boundary-compatible cyclic shears."""

from fractions import Fraction
from itertools import product
from math import gcd

import mpmath as mp
import sympy as sp

mp.mp.dps = 60
rectangles = [
    (Fraction(1, 2), Fraction(2, 3), Fraction(1, 3), Fraction(1, 2)),
    (Fraction(1, 2), Fraction(2, 3), Fraction(1, 2), Fraction(1)),
    (Fraction(2, 3), Fraction(1), Fraction(1, 3), Fraction(1, 2)),
    (Fraction(2, 3), Fraction(1), Fraction(1, 2), Fraction(1)),
]
target = mp.log(2)*mp.log(3)


def moment(rectangle, k):
    a, b, c, d = rectangle
    return sp.Rational((b**k-a**k)*(d**k-c**k)/Fraction(k*k))


for size in range(1, 5):
    dimension = 4*size
    base = sp.zeros(dimension)
    extras = []
    p = sp.zeros(dimension, 1)
    top = sp.zeros(1, dimension)
    top_extras = []
    for sheet, rectangle in enumerate(rectangles):
        for i, a in enumerate(range(1, size+1)):
            p[sheet*size+i] = moment(rectangle, a)
            for j, b in enumerate(range(size+1, 2*size+1)):
                base[sheet*size+i, sheet*size+j] = moment(rectangle, a-b)
        for j, b in enumerate(range(size+1, 2*size+1)):
            top[0, sheet*size+j] = moment(rectangle, -b)
        extra = sp.zeros(dimension, 1)
        for i, a in enumerate(range(1, size+1)):
            extra[sheet*size+i] = moment(rectangle, a-(2*size+1))
        extras.append(extra)
        top_extras.append(moment(rectangle, -(2*size+1)))

    coefficient_range = range(-2, 3) if size <= 2 else range(-1, 2)
    records = []
    for cyclic_coefficients in product(coefficient_range, repeat=4):
        core, border = base.copy(), top.copy()
        for source_sheet in range(4):
            for shift, coefficient in enumerate(cyclic_coefficients):
                column = ((source_sheet+shift) % 4)*size+(size-1)
                core[:, column] += coefficient*extras[source_sheet]
                border[0, column] += coefficient*top_extras[source_sheet]
        determinant = core.det()
        if determinant == 0:
            continue
        A = sp.Rational(determinant)
        B = sp.Rational(-A*(border*core.inv()*p)[0])
        denominator = sp.ilcm(int(A.q), int(B.q))
        Ai, Bi = int(A*denominator), int(B*denominator)
        content = gcd(abs(Ai), abs(Bi))
        Ai, Bi = Ai//content, Bi//content
        value = abs(mp.mpf(Ai)*target+Bi)
        records.append((value, cyclic_coefficients))

    records.sort(key=lambda item: item[0])
    base_value = next(value for value, coefficients in records
                      if coefficients == (0, 0, 0, 0))
    print("size", size,
          "base log|L|", mp.nstr(mp.log(base_value), 12),
          "best log|L|", mp.nstr(mp.log(records[0][0]), 12),
          "best shear", records[0][1])

