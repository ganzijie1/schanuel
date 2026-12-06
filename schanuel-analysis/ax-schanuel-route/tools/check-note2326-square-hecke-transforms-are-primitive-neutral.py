#!/usr/bin/env python3
"""Check primitive invariance under invertible rational square transforms."""

from functools import reduce
from math import gcd

import sympy as sp

c = sp.symbols("c")


def lcm(left, right):
    return abs(left*right)//gcd(left, right)


def primitive_pair(expression):
    polynomial = sp.Poly(sp.expand(expression), c)
    assert polynomial.degree() <= 1
    coefficients = [sp.Rational(polynomial.coeff_monomial(c)),
                    sp.Rational(polynomial.coeff_monomial(1))]
    denominator = reduce(lcm, (int(value.q) for value in coefficients), 1)
    integers = [int(value*denominator) for value in coefficients]
    content = reduce(gcd, (abs(value) for value in integers))
    integers = [value//content for value in integers]
    if integers[0] < 0 or (integers[0] == 0 and integers[1] < 0):
        integers = [-value for value in integers]
    return tuple(integers)


matrix = sp.Matrix([[c-sp.Rational(2, 3), sp.Rational(5, 7)],
                    [sp.Rational(11, 13), sp.Rational(17, 19)]])

for q_value in (4, 36, 6**10):
    hecke = sp.Matrix([[q_value+3, -1], [2*q_value, -2*q_value]])
    right = sp.Matrix([[1, sp.Rational(1, 5)], [0, sp.Rational(7, 11)]])
    assert hecke.det() != 0 and right.det() != 0
    assert primitive_pair((hecke*matrix*right).det()) == primitive_pair(matrix.det())

print("note2326 invertible square Hecke transforms are primitive-neutral")

