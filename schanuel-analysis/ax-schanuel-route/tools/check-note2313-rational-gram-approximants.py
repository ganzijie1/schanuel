#!/usr/bin/env python3
"""Exact structural checks for the rational two-coordinate Gram packet."""

from fractions import Fraction
from math import comb

import sympy as sp

t, u = sp.symbols("t u")


def border(base, i):
    lower = Fraction(1, base)
    return sum(Fraction((-1)**(k+1)*comb(i, k))*(1-lower**k)/k
               for k in range(1, i+1))


def gram_one(base, i, j):
    lower = Fraction(1, base)
    return sum(Fraction((-1)**(a+b)*comb(i, a)*comb(j, b))
               *(1-lower**(a+b))/(a+b)
               for a in range(1, i+1) for b in range(1, j+1))


functions = [sp.Integer(1)] + [
    sp.expand((1-(1-t)**i)*(1-(1-u)**i)) for i in range(1, 9)
]
for size in range(1, 9):
    # Distinct top bidegrees make the functions linearly independent.
    coefficient_matrix = sp.zeros(size+1)
    coefficient_matrix[0, 0] = 1
    for i in range(1, size+1):
        coefficient_matrix[i, i] = sp.Poly(functions[i], t, u).coeff_monomial(t**i*u**i)
    assert coefficient_matrix.det() != 0

    core = sp.Matrix([
        [sp.Rational(gram_one(2, i, j)*gram_one(3, i, j))
         for j in range(1, size+1)]
        for i in range(1, size+1)
    ])
    assert core.det() > 0
    vector = sp.Matrix([
        sp.Rational(border(2, i)*border(3, i))
        for i in range(1, size+1)
    ])
    assert (vector.T*core.inv()*vector)[0] > 0

print("note2313 rational Gram structure and exact positive cores verified")
