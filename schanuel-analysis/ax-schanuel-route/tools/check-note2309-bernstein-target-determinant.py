#!/usr/bin/env python3
"""Exact checks for the target-bearing Bernstein determinant."""

from fractions import Fraction
from math import comb, factorial

import sympy as sp


def one_moment(base, k):
    if k == 0:
        raise ValueError
    return Fraction(base**k-1, k*base**k)


def moment(k, target):
    if k == 0:
        return target
    value = one_moment(2, k)*one_moment(3, k)
    return sp.Rational(value.numerator, value.denominator)


def valuation(value, prime):
    value = sp.Rational(value)
    a, b, result = int(value.p), int(value.q), 0
    while a and a % prime == 0:
        a //= prime
        result += 1
    while b % prime == 0:
        b //= prime
        result -= 1
    return result


for prime in (5, 7, 11, 13):
    # Any p-integral rational target has the same valuation result.
    target = sp.Rational(5, 7) if prime != 7 else sp.Rational(5, 8)
    matrix = sp.Matrix([
        [sum(comb(prime, level)*(-1)**t*comb(prime-level, t)
             * moment(column+level+t, target)
             for t in range(prime-level+1))
         for column in range(prime)]
        for level in range(prime)
    ])
    residue = []
    for row in range(prime):
        line = []
        row_scale = prime**2 if row == 0 else prime
        for column in range(prime):
            value = sp.Rational(row_scale*matrix[row, column])
            assert int(value.q) % prime != 0
            line.append(int(value.p)*pow(int(value.q), -1, prime) % prime)
        residue.append(line)
    assert sp.Matrix(residue).det() % prime != 0


# Bernstein--Vandermonde factorization.
for degree in range(1, 5):
    points = sp.symbols(f"z0:{degree}")
    matrix = sp.Matrix([
        [comb(degree, level)*points[j]**level
         *(1-points[j])**(degree-level)
         for j in range(degree)]
        for level in range(degree)
    ])
    vandermonde = sp.prod(points[j]-points[i]
                          for i in range(degree)
                          for j in range(i+1, degree))
    constant = sp.Rational(degree**degree, factorial(degree)) \
        * sp.prod(comb(degree-1, level) for level in range(degree))
    assert sp.factor(matrix.det()
                     - constant*sp.prod(1-z for z in points)*vandermonde) == 0

print("note2309 target determinant valuation and Bernstein--Vandermonde identity verified")
