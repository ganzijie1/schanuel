#!/usr/bin/env python3
"""Symbolic checks for Note 2129's norm and Veronese identities."""

from __future__ import annotations

import sympy as sp


# A quadratic-coefficient relation and its rational coefficient norm.
x, y = sp.symbols("x y")
r = sp.sqrt(2)
F = x**2 + r * x * y + (1 + r) * y + 3
F_conjugate = x**2 - r * x * y + (1 - r) * y + 3
P = sp.expand(F * F_conjugate)
assert all(coefficient.is_Rational for coefficient in sp.Poly(P, x, y).coeffs())
assert P != 0

# Homogenization and dilation identity in a generic two-log model.
z0, z1, z2, s = sp.symbols("z0 z1 z2 s")
d = sp.Poly(P, x, y).total_degree()
P_hom = sp.expand(z0**d * P.subs({x: z1 / z0, y: z2 / z0}))
assert sp.Poly(P_hom, z0, z1, z2).total_degree() == d
L1, L2 = sp.symbols("L1 L2")
assert sp.factor(P_hom.subs({z0: s, z1: s * L1, z2: s * L2})
                 - s**d * P.subs({x: L1, y: L2})) == 0

# The coefficient vector is a rational hyperplane on the degree-d Veronese.
monomials = []
for a0 in range(d + 1):
    for a1 in range(d - a0 + 1):
        a2 = d - a0 - a1
        monomials.append(z0**a0 * z1**a1 * z2**a2)
poly_h = sp.Poly(P_hom, z0, z1, z2)
coefficients = [poly_h.coeff_monomial(monomial) for monomial in monomials]
assert all(coefficient.is_Rational for coefficient in coefficients)
veronese_on_line = [monomial.subs({z0: s, z1: s * L1, z2: s * L2})
                     for monomial in monomials]
pairing = sp.expand(sum(c * m for c, m in zip(coefficients,
                                             veronese_on_line)))
assert sp.factor(pairing - s**d * P.subs({x: L1, y: L2})) == 0

# Label-relative increments remove an arbitrary affine representative.
u1, u2 = sp.symbols("u1 u2")
Y1, Y2 = u1 + s * L1, u2 + s * L2
relative = P_hom.subs({z0: s, z1: Y1 - u1, z2: Y2 - u2})
assert sp.factor(relative - s**d * P.subs({x: L1, y: L2})) == 0

print("PASS: Note 2129 norm, homogenization, and labelled Veronese identities")
