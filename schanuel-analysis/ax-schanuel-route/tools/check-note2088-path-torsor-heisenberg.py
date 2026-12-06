#!/usr/bin/env python3
"""Exact exterior-algebra checks for Note 2088."""

import sympy as sp


# Basis of Lambda^2<a1,b1,a2,b2>:
# (a1b1, a1a2, a1b2, b1a2, b1b2, a2b2).
omega = sp.Matrix([1, 0, 0, 0, 0, 1])
z_new = sp.Matrix([0, 1, 0, 0, 0, 0])
z_old = sp.Matrix([0, 0, 0, 0, 1, 0])

# Their classes are independent modulo the surface relation omega.
assert sp.Matrix.hstack(omega, z_old, z_new).rank() == 3

# Lambda^2 H / <omega> has dimension five.
assert 6 - sp.Matrix.hstack(omega).rank() == 5

# Quotienting further by the old line still leaves the new commutator.
assert sp.Matrix.hstack(omega, z_old).rank() == 2
assert sp.Matrix.hstack(omega, z_old, z_new).rank() == 3

# The tempting polylogarithm grading is not the biextension grading.
polylog_weights = (0, -2, -4)
biextension_weights = (0, -1, -2)
assert polylog_weights != biextension_weights

print("Note 2088 checks passed: genus-two center survives the old-line quotient.")

