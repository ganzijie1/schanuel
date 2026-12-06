"""Check the S-integer zeta leading term for S={2,3,infinity}."""

import sympy as sp


s = sp.symbols("s")
l2, l3 = sp.symbols("l2 l3", nonzero=True)

# Only zeta(0) is needed for the order-two leading coefficient.
zeta_at_zero = -sp.Rational(1, 2)
euler_2 = 1 - sp.exp(-s * l2)
euler_3 = 1 - sp.exp(-s * l3)
leading_product = sp.series(zeta_at_zero * euler_2 * euler_3, s, 0, 3).removeO()
assert sp.expand(leading_product) == -s**2 * l2 * l3 / 2
assert -sp.diff(leading_product, s, 2).subs(s, 0) == l2 * l3

regulator_matrix = sp.Matrix([[-l2, 0], [0, -l3]])
assert regulator_matrix.det() == l2 * l3

print("S-integer leading term and rank-two regulator determinant verified")
