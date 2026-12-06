#!/usr/bin/env python3
"""Exact primitive ledger for the labelled Ferrers arrowhead packet."""

from fractions import Fraction
from math import gcd

import mpmath as mp
import sympy as sp

mp.mp.dps = 80


def moment(rectangle, k):
    a, b, c, d = rectangle
    return (b**k-a**k)*(d**k-c**k)/Fraction(k*k)


def primitive_form(rectangles, rows, columns):
    A = sp.Rational(1)
    schur = sp.Rational(0)
    for rectangle in rectangles:
        K = sp.Matrix([[sp.Rational(moment(rectangle, a-b))
                        for b in columns] for a in rows])
        p = sp.Matrix([sp.Rational(moment(rectangle, a)) for a in rows])
        q = sp.Matrix([[sp.Rational(moment(rectangle, -b))
                        for b in columns]])
        A *= K.det()
        schur += (q*K.inv()*p)[0]
    B = -A*schur
    A, B = sp.Rational(A), sp.Rational(B)
    denominator = sp.ilcm(int(A.q), int(B.q))
    Ai, Bi = int(A*denominator), int(B*denominator)
    content = gcd(abs(Ai), abs(Bi))
    return Ai//content, Bi//content


whole = [(Fraction(1, 2), Fraction(1),
          Fraction(1, 3), Fraction(1))]
four_sheets = [
    (a, b, c, d)
    for a, b in ((Fraction(1, 2), Fraction(2, 3)),
                 (Fraction(2, 3), Fraction(1)))
    for c, d in ((Fraction(1, 3), Fraction(1, 2)),
                 (Fraction(1, 2), Fraction(1)))
]
target = mp.log(2)*mp.log(3)

for size in range(1, 9):
    shapes = {
        "block": (list(range(1, size+1)),
                  list(range(size+1, 2*size+1))),
        "parity": (list(range(1, 2*size, 2)),
                   list(range(2, 2*size+1, 2))),
        "balanced": (list(range(-size, 0)),
                     list(range(1, size+1))),
    }
    for sheet_name, rectangles in (("one", whole), ("four", four_sheets)):
        for shape_name, (rows, columns) in shapes.items():
            Ai, Bi = primitive_form(rectangles, rows, columns)
            value = abs(mp.mpf(Ai)*target+Bi)
            error = abs(-mp.mpf(Bi)/Ai-target)
            print(size, sheet_name, shape_name,
                  "log|L|=", mp.nstr(mp.log(value), 12),
                  "root-error=", mp.nstr(error, 12),
                  "height-digits=", len(str(max(abs(Ai), abs(Bi)))))

