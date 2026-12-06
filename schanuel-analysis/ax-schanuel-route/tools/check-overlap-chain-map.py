#!/usr/bin/env python3
"""Exact symbolic audit of the lower/upper chart overlap chain map."""

import sympy as sp


s, z = sp.symbols("s z", nonzero=True)
J = lambda x: sp.Matrix([[-x, -1], [x**2, x]])
S = sp.Matrix([[0, 1], [1, 0]])

def simp_matrix(matrix):
    return matrix.applyfunc(sp.simplify)


assert simp_matrix(S * J(1 / s) * S + s**-2 * J(s)) == sp.zeros(2)
delta_low = z * J(s)
delta_up = s**2 * z * J(1 / s)
assert simp_matrix(S * delta_up * S + delta_low) == sp.zeros(2)

k_low = sp.Matrix([1, -s])
k_up = sp.Matrix([1, -1 / s])
assert simp_matrix(S * k_up + s**-1 * k_low) == sp.zeros(2, 1)
print("overlap chain-map identities passed")
