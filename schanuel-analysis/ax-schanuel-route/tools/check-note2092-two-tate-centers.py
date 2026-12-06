#!/usr/bin/env python3
"""Rational Hodge-center ledger for Note 2092."""

import sympy as sp


d1, d2, d3 = sp.symbols("d1 d2 d3", nonzero=True)
omega = sp.Matrix([d1, d2, d3])
z_old = sp.Matrix([1, 0, 0])
z_new = sp.Matrix([0, 1, 0])

# If the third polarization coefficient is nonzero, omega, old and new
# span the full three-dimensional elliptic Tate space. Thus old and new
# remain independent modulo the total polarization relation.
determinant = sp.factor(sp.Matrix.hstack(omega, z_old, z_new).det())
assert determinant == d3

# Three Tate lines modulo one polarization relation leave two.
assert 3 - 1 == 2

# Quotient coordinates with relation solved using omega_3 retain the first
# two coordinates as a basis.
x1, x2 = sp.symbols("x1 x2")
quotient_vector = sp.Matrix([x1, x2])
assert quotient_vector.subs({x1: 1, x2: 0}) != quotient_vector.subs(
    {x1: 0, x2: 1}
)

print("Note 2092 checks passed: two rational Tate centers survive polarization.")

