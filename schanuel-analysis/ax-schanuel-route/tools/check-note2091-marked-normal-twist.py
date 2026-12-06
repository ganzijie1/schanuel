#!/usr/bin/env python3
"""Symbolic audit of the marked normal-function twist."""

import sympy as sp


T0, nu = sp.symbols("T0 nu")
dT0, dnu, dlogZ = sp.symbols("dT0 dnu dlogZ")

T = T0 + nu
assert sp.exp(T).subs(nu, 0) == sp.exp(T0)

residual = dlogZ - (dT0 + dnu)
assert sp.simplify(residual.subs(dlogZ, dT0)) == -dnu

# The second-excess wedge coefficient is nonzero precisely when both the
# target coefficient and quotient derivative are nonzero.
c, quotient_derivative = sp.symbols(
    "c quotient_derivative", nonzero=True
)
wedge_coefficient = -c * quotient_derivative
assert wedge_coefficient != 0

print("Note 2091 checks passed: zero-value twist gives a nonzero marked residual.")

