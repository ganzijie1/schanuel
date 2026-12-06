#!/usr/bin/env python3
"""Exact algebraic models for Note 2180's horizontal-kernel lemmas."""

import sympy as sp


t = sp.symbols("t")

# A nontrivial gauge model M=G M0 H has M'=A M+M B.
G = sp.Matrix([[1, t], [0, 1]])
H = sp.Matrix([[1, 0], [t, 1]])
M0 = sp.Matrix([[1, 0], [0, 0]])
M = G * M0 * H
A = sp.diff(G, t) * G.inv()
B = H.inv() * sp.diff(H, t)
assert sp.simplify(sp.diff(M, t) - A * M - M * B) == sp.zeros(2)

# c'= -Bc and M(0)c(0)=0 propagate Mc=0.
c = H.inv() * sp.Matrix([0, 1])
assert sp.simplify(sp.diff(c, t) + B * c) == sp.zeros(2, 1)
assert sp.simplify(M * c) == sp.zeros(2, 1)

# Determinant zero alone permits a moving, nonhorizontal kernel.
moving = sp.Matrix([[1, t], [0, 0]])
moving_kernel = sp.Matrix([-t, 1])
assert moving.det() == 0
assert moving * moving_kernel == sp.zeros(2, 1)
assert sp.diff(moving_kernel, t) != sp.zeros(2, 1)

# Fixed-kernel Hermite interpolation: total multiplicity delta+1 kills
# every coordinate polynomial of degree at most delta.
delta = 5
coeffs = sp.symbols(f"a0:{delta + 1}")
g = sum(coeffs[j] * t**j for j in range(delta + 1))
conditions = []
for point, multiplicity in ((-1, 2), (2, 3), (4, 1)):
    for order in range(multiplicity):
        conditions.append(sp.diff(g, t, order).subs(t, point))
assert sp.linsolve(conditions, coeffs) == {tuple(0 for _ in coeffs)}

print("PASS note2180: connection closure propagates a fixed kernel; determinant zero alone does not")

