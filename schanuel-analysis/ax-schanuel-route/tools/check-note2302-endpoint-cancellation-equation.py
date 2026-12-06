#!/usr/bin/env python3
"""Symbolic checks for Note 2302's endpoint cancellation equation."""

import sympy as sp

x = sp.symbols("x", real=True)
qstar = x * (x**4 - x**3 + 2*x**2 - 2*x + 1)
ideal = x * (x - 1) * (1 + x**2)**2
rho = 4 * (1+x)**2 / (1+x**2)**2

assert qstar.subs(x, 0) == 0
assert qstar.subs(x, 1) == 1
for root in (sp.I, -sp.I):
    assert sp.simplify(qstar.subs(x, root) - 1) == 0
    assert sp.simplify(sp.diff(qstar, x).subs(x, root)) == 0
assert sp.factor(ideal**2 * rho - 4*x**2*(1-x**4)**2) == 0

# The block determinant/Schur-complement identity is polynomial and does not
# require invertibility until the final quotient is taken.
for size in range(1, 5):
    K = sp.Matrix(size, size, lambda i, j: sp.Symbol(f"k{i}_{j}"))
    left = sp.Matrix(size, 1, lambda i, _: sp.Symbol(f"c{i}"))
    right = sp.Matrix(1, size, lambda _, j: sp.Symbol(f"r{j}"))
    z = sp.Symbol("z")
    block = sp.BlockMatrix([[sp.Matrix([[z]]), right], [left, K]]).as_explicit()
    assert sp.expand(block.det() - (z*K.det() - (right*K.adjugate()*left)[0])) == 0

print("note2302 period section, rational core, and Schur identity verified")
