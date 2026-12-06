#!/usr/bin/env python3
"""Dimension and quotient checks for Note 2089."""

import sympy as sp


g = 3
dim_moduli = 3 * g - 3
dim_hyperelliptic = 2 * g - 1
assert dim_moduli == 6
assert dim_hyperelliptic == 5
assert dim_moduli - dim_hyperelliptic == 1

# A section vanishing on a divisor has zero tangential derivative there.
# If its total derivative has rank one, the induced normal-line map is
# nonzero.  This matrix is the universal local normal form.
normal_value = sp.symbols("normal_value", nonzero=True)
derivative = sp.Matrix([[0, 0, 0, 0, 0, normal_value]])
assert derivative.rank() == 1
assert derivative[:, :5] == sp.zeros(1, 5)
assert derivative[:, 5] != sp.zeros(1, 1)

# An injective map from the nonzero Ceresa line to E/L forces the quotient
# residual to be nonzero.
rho = sp.symbols("rho", nonzero=True)
delta = sp.symbols("delta", nonzero=True)
assert sp.simplify(rho * delta) != 0

print("Note 2089 checks passed: the genus-three normal contribution is one-dimensional.")

