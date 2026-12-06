#!/usr/bin/env python3
"""Checks the Note 2215 counterexample and Note 2221 shifted Ferrers block."""

import sympy as sp


# P(X)=X-a: the value row kills c_P, the derivative row does not.
a = sp.symbols("a")
c = sp.Matrix([-a, 1])
assert (sp.Matrix([[1, a]])*c)[0] == 0
assert (sp.Matrix([[0, 1]])*c)[0] == 1


z = sp.symbols("z")
for r in range(1, 7):
    epsilon = sp.symbols(f"epsilon_{r}", nonzero=True)
    higher = sp.symbols("h0:12")
    series = epsilon*z**r + sum(higher[q-r-1]*z**q
                                for q in range(r + 1, r + 8))
    for m in range(1, 7):
        matrix = sp.Matrix(m, m, lambda i, j:
                           sp.expand(series).coeff(z, r + i - j)
                           if r + i - j >= 0 else 0)
        assert sp.expand(matrix.det()) == epsilon**m

print("note2221 fixed-kernel counterexample and shifted Ferrers determinant verified")
