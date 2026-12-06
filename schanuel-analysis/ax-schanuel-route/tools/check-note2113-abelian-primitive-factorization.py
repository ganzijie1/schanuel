#!/usr/bin/env python3
"""Checks divisor and double-divisor primitive factorizations in examples."""

import sympy as sp

x, y = sp.symbols("x y")
F = x + y**2 + 1
Q = x**2 + x*y + 3
c = sp.Integer(5)

# A primitive constant on F=0 differs from the constant by an F multiple.
P = c + F * Q
omega = (sp.diff(P, x), sp.diff(P, y))
restriction = sp.expand(P.subs(x, -y**2 - 1))
assert restriction == c
assert sp.expand(sp.diff(omega[1], x) - sp.diff(omega[0], y)) == 0

# If dP is coefficientwise divisible by F, the primitive has F^2.
R = x - 2*y + 4
P2 = c + F**2 * R
dP2 = [sp.diff(P2, variable) for variable in (x, y)]
assert all(sp.rem(component, F, x) == 0 for component in dP2)
assert sp.rem(P2 - c, F**2, x) == 0

# The two equations have a common factor and hence only one generic conormal.
grad_F = sp.Matrix([sp.diff(F, x), sp.diff(F, y)])
grad_P_on_D = sp.Matrix([sp.diff(P, x), sp.diff(P, y)]).subs(x, -y**2 - 1)
grad_F_on_D = grad_F.subs(x, -y**2 - 1)
assert sp.Matrix.hstack(grad_F_on_D, grad_P_on_D).rank() == 1

print("PASS: Note 2113 abelian primitive factorization and double multiplicity")
