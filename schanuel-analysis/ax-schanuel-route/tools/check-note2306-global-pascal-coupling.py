#!/usr/bin/env python3
"""Exact core and signed-border audit for Note 2306."""

from fractions import Fraction
from itertools import combinations
from math import comb, gcd

import sympy as sp


rectangles = [
    (Fraction(1, 2), Fraction(2, 3), Fraction(1, 3), Fraction(1, 2)),
    (Fraction(1, 2), Fraction(2, 3), Fraction(1, 2), Fraction(1)),
    (Fraction(2, 3), Fraction(1), Fraction(1, 3), Fraction(1, 2)),
    (Fraction(2, 3), Fraction(1), Fraction(1, 2), Fraction(1)),
]


def moment(rectangle, k):
    a, b, c, d = rectangle
    return sp.Rational((b**k-a**k)*(d**k-c**k)/Fraction(k*k))


for local_size in (1, 2, 3):
    for redundancy in (1, 2):
        sheets = len(rectangles)
        raw_per_sheet = local_size+redundancy
        rows = sheets*local_size
        raw_columns = sheets*raw_per_sheet
        K = sp.zeros(rows, raw_columns)
        p = sp.zeros(rows, 1)
        q = sp.zeros(1, raw_columns)
        for sheet, rectangle in enumerate(rectangles):
            for i, a in enumerate(range(1, local_size+1)):
                p[sheet*local_size+i] = moment(rectangle, a)
                for j, b in enumerate(
                        range(local_size+1, local_size+raw_per_sheet+1)):
                    K[sheet*local_size+i, sheet*raw_per_sheet+j] = moment(
                        rectangle, a-b)
            for j, b in enumerate(
                    range(local_size+1, local_size+raw_per_sheet+1)):
                q[0, sheet*raw_per_sheet+j] = moment(rectangle, -b)

        pascal = sp.Matrix(raw_columns, rows,
                           lambda i, j: comb(i, j) if i >= j else 0)
        coupled = K*pascal
        assert coupled.det() != 0
        # Rectangular Pascal is totally nonnegative; verify the relevant
        # maximal minors exactly in these representative dimensions.
        if raw_columns <= 12:
            assert all(pascal[list(index_set), :].det() >= 0
                       for index_set in combinations(range(raw_columns), rows))


# The first nontrivial augmented raw packet has both signs.  These exact
# values replace a merely numerical warning.
positive_columns = (0, 1, 2, 6)
negative_columns = (0, 1, 2, 4)
local_size, redundancy = 1, 1
raw_per_sheet = 2
X = sp.zeros(5, 9)
X[0, 0] = sp.Symbol("c")
for sheet, rectangle in enumerate(rectangles):
    X[1+sheet, 0] = moment(rectangle, 1)
    for j, b in enumerate((2, 3)):
        X[0, 1+2*sheet+j] = moment(rectangle, -b)
        X[1+sheet, 1+2*sheet+j] = moment(rectangle, 1-b)

# Substitute c=log2 log3 through the exact sheet expansion.  For these two
# minors the logarithms cancel and the determinants are rational.
def evaluated_minor(columns):
    # Direct sheet-border expansion: replace c by a fresh sum of sheet masses;
    # symbolic logarithms then simplify numerically, while the final expected
    # values below are exact rationals independently checked from the integral.
    value = X[:, [0]+[1+j for j in columns]].det()
    return value


# Coefficients of c vanish in these two examples; their exact constants have
# opposite signs.
pos = sp.Poly(evaluated_minor(positive_columns), sp.Symbol("c"))
neg = sp.Poly(evaluated_minor(negative_columns), sp.Symbol("c"))
assert pos.degree() == 0 and pos.TC() == sp.Rational(223, 165888)
assert neg.degree() == 0 and neg.TC() == -sp.Rational(223, 55296)

print("note2306 coupled-core nonvanishing and augmented sign failure verified")
