#!/usr/bin/env python3
"""Exact p-adic audits for Note 2308's Bernstein Ferrers block."""

from fractions import Fraction
from math import comb

import sympy as sp


def one_moment(base, k):
    return Fraction(base**k-1, k*base**k)


def moment(k):
    assert k > 0
    return one_moment(2, k)*one_moment(3, k)


def valuation(value, prime):
    numerator, denominator = value.numerator, value.denominator
    result = 0
    while numerator and numerator % prime == 0:
        numerator //= prime
        result += 1
    while denominator % prime == 0:
        denominator //= prime
        result -= 1
    return result


def bernstein_moment(prime, level, column):
    return sum((
        Fraction(comb(prime, level)*(-1)**t*comb(prime-level, t))
        * moment(column+level+t)
        for t in range(prime-level+1)
    ), Fraction(0))


for prime in (5, 7, 11, 13):
    size = prime-1
    matrix = [[bernstein_moment(prime, level, column)
               for column in range(1, prime)]
              for level in range(1, prime)]

    residue = []
    for level in range(1, prime):
        line = []
        for column in range(1, prime):
            value = matrix[level-1][column-1]*prime
            assert value.denominator % prime != 0
            line.append(value.numerator*pow(value.denominator, -1, prime) % prime)
            if level+column > prime:
                assert line[-1] == 0
            if level+column == prime:
                assert line[-1] != 0
        residue.append(line)
    assert sp.Matrix(residue).det() % prime != 0

    rational_matrix = sp.Matrix([
        [sp.Rational(value.numerator, value.denominator) for value in line]
        for line in matrix
    ])
    determinant = sp.Rational(rational_matrix.det())
    assert valuation(Fraction(int(determinant.p), int(determinant.q)), prime) == -size

print("note2308 Bernstein prime Ferrers valuations verified")
