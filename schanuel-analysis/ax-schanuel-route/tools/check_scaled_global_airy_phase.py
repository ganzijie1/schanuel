"""Symbolic checks for the common complex/Dwork phase of Note 809."""

import sympy as sp


z, x, pi, e0 = sp.symbols("z x pi e0", nonzero=True)
a = -x / pi
Psi = pi * (z**3 - 1) - x * z

assert sp.expand(Psi - pi * (z**3 - 1 + a * z)) == 0
assert sp.expand(Psi.subs(z, 1) + x) == 0

# For odd p, the constant -1 contributes no Dwork splitting factor.
for p in (5, 7, 11, 13):
    assert (-1) - (-1) ** p == 0

# Marked reduction and the return part of nabla_x(e2).
z2_reduction = (x * sp.Symbol("e1") - e0) / (3 * pi)
nabla_e2 = sp.expand(-z2_reduction)
assert nabla_e2.coeff(e0) == sp.Rational(1, 3) / pi

# Coordinate conversion turns the ramified x-row back into the unit a-row.
return_x = sp.Rational(1, 3) / pi
dx_over_da = -pi
assert sp.simplify(return_x * dx_over_da) == -sp.Rational(1, 3)

print("scaled global Airy phase checks passed")
