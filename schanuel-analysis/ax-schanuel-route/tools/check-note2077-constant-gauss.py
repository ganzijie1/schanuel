#!/usr/bin/env python3
"""Algebraic constant-Gauss checks supporting Note 2077."""

import sympy as sp

x, y, z = sp.symbols("x y z")

# A hyperplane has constant projective gradient.
alpha = sp.Matrix([sp.Integer(2), sp.Integer(-3), sp.Integer(5)])
F_linear = 2*x-3*y+5*z-7
grad_linear = sp.Matrix([sp.diff(F_linear, v) for v in (x, y, z)])
assert grad_linear == alpha

# Nonlinear irreducible test hypersurfaces have visibly moving Gauss maps.
F_quad = x**2 + y*z - 1
grad_quad = sp.Matrix([sp.diff(F_quad, v) for v in (x, y, z)])
assert grad_quad == sp.Matrix([2*x, z, y])
assert grad_quad.subs({x: 1, y: 0, z: 0}).cross(
       grad_quad.subs({x: 0, y: 1, z: 1})) != sp.zeros(3, 1)

# Plane-curve case: nonlinearity gives a nonconstant P^1 Gauss ratio.
t = sp.symbols("t")
curve = {x: t, y: t**2}
F_curve = y-x**2
gx = sp.diff(F_curve, x).subs(curve)
gy = sp.diff(F_curve, y).subs(curve)
ratio = sp.cancel(gx/gy)
assert sp.diff(ratio, t) != 0

# Linear-algebra ledger: a second independent conormal lowers the
# distribution-to-normal rank.
J_full = sp.Matrix([[1, 0], [0, 1], [1, 1]])
J_drop = sp.Matrix([[1, 0], [2, 0], [3, 0]])
assert J_full.rank() == 2 and len(J_full.T.nullspace()) == 1
assert J_drop.rank() == 1 and len(J_drop.T.nullspace()) == 2

print("Note 2077 checks passed: hyperplane constant Gauss, moving nonlinear "
      "Gauss maps, the plane-curve case, and second-conormal rank drop.")
