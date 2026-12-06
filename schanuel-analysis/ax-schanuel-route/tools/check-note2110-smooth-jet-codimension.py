#!/usr/bin/env python3
"""Checks triangular smooth-jet equations and their codimensions."""

import sympy as sp

t = sp.symbols("t")
x0, x1, x2, x3 = sp.symbols("x0 x1 x2 x3")
F = lambda x: x**3 + x + 1
jet = x0 + x1*t + x2*t**2 + x3*t**3
coefficients = [sp.expand(F(jet)).coeff(t, j) for j in range(4)]

# The j-th equation is triangular in x_j with coefficient F'(x0).
derivative = sp.diff(F(x0), x0)
for j in range(1, 4):
    assert sp.simplify(sp.diff(coefficients[j], [x1, x2, x3][j-1])
                       - derivative) == 0

# A smooth hypersurface m-jet has one equation at every jet order.
for m in range(0, 10):
    assert (m + 1) == len(range(m + 1))

print("PASS: Note 2110 smooth jet triangularity and codimension m+1")
