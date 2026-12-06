#!/usr/bin/env python3
"""Checks the finite algebra behind Note 2223's algebraicity no-go."""

from itertools import combinations
from math import lcm

import sympy as sp


S = sp.symbols("S", transcendental=True)
moments = [sp.Integer(0)]*30
moments[0], moments[1] = S, 3*S - 2
for n in range(1, 29):
    moments[n + 1] = sp.cancel(
        (3*(2*n + 1)*moments[n] - n*moments[n - 1])/sp.Integer(n + 1)
    )


def lcm_upto(n):
    value = 1
    for j in range(1, n + 1):
        value = lcm(value, j)
    return value


for m in range(1, 5):
    matrix = sp.Matrix(m, 2*m, lambda i, j:
                       lcm_upto(m + j)*moments[1 + i + j])
    degrees = []
    for columns in combinations(range(2*m), m):
        minor = sp.Poly(sp.expand(matrix[:, columns].det()), S)
        if not minor.is_zero:
            degrees.append(minor.degree())
    assert degrees and min(degrees) > 0
    assert sp.Poly(matrix[:, :m].det(), S).degree() == m


# Algebraic coefficient fields are closed under matrix products and minors.
x = sp.symbols("x")
A = sp.Matrix([[1 + x, 2], [3, 4 - x]])
L = sp.Matrix([[1, 1], [0, 1]])
R = sp.Matrix([[1, 0], [-1, 1]])
assert all(entry in sp.QQ.frac_field(x) for entry in list(L*A*R))
assert (L*A*R).det() == A.det()*L.det()*R.det()

print("note2223 beta minors are nonconstant and algebraic operations preserve the field")
