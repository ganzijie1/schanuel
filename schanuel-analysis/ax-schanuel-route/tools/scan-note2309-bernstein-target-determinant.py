#!/usr/bin/env python3
"""Primitive affine-form scan for Note 2309."""

from fractions import Fraction
from math import comb, gcd

import mpmath as mp
import sympy as sp

mp.mp.dps = 100
c = sp.symbols("c")


def one_moment(base, k):
    if k == 0:
        raise ValueError
    return Fraction(base**k-1, k*base**k)


def moment(k):
    if k == 0:
        return c
    value = one_moment(2, k)*one_moment(3, k)
    return sp.Rational(value.numerator, value.denominator)


for prime in (3, 5, 7, 11, 13):
    matrix = sp.Matrix([
        [sum(comb(prime, level)*(-1)**t*comb(prime-level, t)
             * moment(column+level+t)
             for t in range(prime-level+1))
         for column in range(prime)]
        for level in range(prime)
    ])
    polynomial = sp.Poly(sp.factor(matrix.det()), c)
    A = sp.Rational(polynomial.coeff_monomial(c))
    B = sp.Rational(polynomial.coeff_monomial(1))
    denominator = sp.ilcm(int(A.q), int(B.q))
    Ai, Bi = int(A*denominator), int(B*denominator)
    content = gcd(abs(Ai), abs(Bi))
    Ai, Bi = Ai//content, Bi//content
    value = abs(mp.mpf(Ai)*mp.log(2)*mp.log(3)+Bi)
    error = abs(-mp.mpf(Bi)/Ai-mp.log(2)*mp.log(3))
    print(prime, "log|L|=", mp.nstr(mp.log(value), 14),
          "root-error=", mp.nstr(error, 12),
          "height-digits=", len(str(max(abs(Ai), abs(Bi)))))

