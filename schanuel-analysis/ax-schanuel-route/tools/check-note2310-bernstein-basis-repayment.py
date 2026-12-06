#!/usr/bin/env python3
"""Exact basis-change and primitive-invariance checks for Note 2310."""

from fractions import Fraction
from math import comb, gcd

import sympy as sp

z, c = sp.symbols("z c")


def one_moment(base, k):
    if k == 0:
        raise ValueError
    return Fraction(base**k-1, k*base**k)


def moment(k):
    if k == 0:
        return c
    value = one_moment(2, k)*one_moment(3, k)
    return sp.Rational(value.numerator, value.denominator)


def primitive_pair(polynomial):
    A = sp.Rational(polynomial.coeff_monomial(c))
    B = sp.Rational(polynomial.coeff_monomial(1))
    denominator = sp.ilcm(int(A.q), int(B.q))
    Ai, Bi = int(A*denominator), int(B*denominator)
    content = gcd(abs(Ai), abs(Bi))
    return Ai//content, Bi//content


for size in range(1, 8):
    # Row coefficient transform from (1-z)z^i to B_{N,l}.
    transition = sp.zeros(size)
    for level in range(size):
        polynomial = sp.Poly(
            sp.expand(comb(size, level)*z**level*(1-z)**(size-level)/(1-z)),
            z,
        )
        for (power,), coefficient in polynomial.terms():
            transition[level, power] = coefficient

    expected = sp.Rational(size**size, sp.factorial(size)) \
        * sp.prod(comb(size-1, level) for level in range(size))
    assert transition.det() == expected

    hankel = sp.Matrix([
        [moment(i+j)-moment(i+j+1) for j in range(size)]
        for i in range(size)
    ])
    bernstein = sp.Matrix([
        [sum(comb(size, level)*(-1)**t*comb(size-level, t)
             * moment(column+level+t)
             for t in range(size-level+1))
         for column in range(size)]
        for level in range(size)
    ])
    assert bernstein == transition*hankel
    assert sp.factor(bernstein.det()-expected*hankel.det()) == 0
    assert primitive_pair(sp.Poly(bernstein.det(), c)) \
        == primitive_pair(sp.Poly(hankel.det(), c))

print("note2310 Bernstein basis repayment and primitive invariance verified")
