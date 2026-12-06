#!/usr/bin/env python3
"""Structural and rank-one target checks for Note 2311."""

from fractions import Fraction
from math import comb

import sympy as sp

z, c = sp.symbols("z c")


def one_moment(base, k):
    if k == 0:
        raise ValueError
    return Fraction(base**k-1, k*base**k)


def rational_moment(k):
    if k == 0:
        return sp.Rational(0)
    value = one_moment(2, k)*one_moment(3, k)
    return sp.Rational(value.numerator, value.denominator)


for exponents in ((0, 1, 2), (0, 2, 4), (0, 1, 4, 7)):
    size = len(exponents)
    rational = sp.Matrix([
        [sum((-1)**t*comb(a, t)*rational_moment(j+t)
             for t in range(a+1))
         for j in range(size)]
        for a in exponents
    ])
    target_matrix = rational.copy()
    for row in range(size):
        target_matrix[row, 0] += c
    polynomial = sp.Poly(sp.expand(target_matrix.det()), c)
    assert polynomial.degree() == 1

    coefficient_matrix = rational.copy()
    for row in range(size):
        coefficient_matrix[row, 0] = 1
    assert polynomial.coeff_monomial(c) == coefficient_matrix.det()

    points = sp.symbols(f"x0:{size}")
    left = sp.Matrix([[(1-points[j])**a for j in range(size)]
                      for a in exponents])
    right = sp.Matrix([[points[j]**k for j in range(size)]
                       for k in range(size)])
    # Representative increasing rational points certify the common sign.
    substitution = {point: sp.Rational(j+1, size+2)
                    for j, point in enumerate(points)}
    right_sign = sp.sign(right.det().subs(substitution))
    left_sign = sp.sign(left.det().subs(substitution))
    assert right_sign != 0
    assert left_sign == (-1)**(size*(size-1)//2)*right_sign

print("note2311 Muntz target rank and generalized-Vandermonde signs verified")
