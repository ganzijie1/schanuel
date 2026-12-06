#!/usr/bin/env python3
"""Symbolic audit of a Gauss-degenerate translate with trivial stabilizer."""

from __future__ import annotations

import sympy as sp


x, y, z = sp.symbols("x y z")
dx, dy, dz = sp.symbols("dx dy dz")
variables = sp.Matrix([x, y, z])
f = x * z - y ** 2
gradient = sp.Matrix([sp.diff(f, variable) for variable in variables])
hessian = sp.hessian(f, variables)
point = {x: 1, y: 1, z: 1}
normal = gradient.subs(point)

# Radial and transverse tangent vectors at the smooth cone point.
radial = sp.Matrix([1, 1, 1])
transverse = sp.Matrix([1, 0, -1])
assert (normal.T * radial)[0] == 0
assert (normal.T * transverse)[0] == 0
second_form = sp.Matrix.hstack(radial, transverse).T * hessian * sp.Matrix.hstack(
    radial, transverse
)
assert second_form == sp.Matrix([[0, 0], [0, -2]])
assert second_form.rank() == 1

# A translation stabilizer direction d would make D_d f vanish identically:
# its degree is one, so it cannot be a nonzero multiple of the quadratic f.
directional = sp.expand(dx * sp.diff(f, x) + dy * sp.diff(f, y) + dz * sp.diff(f, z))
poly = sp.Poly(directional, x, y, z)
equations = list(poly.coeffs())
solution = sp.solve(equations, (dx, dy, dz), dict=True)
assert solution == [{dx: 0, dy: 0, dz: 0}]

# For Sigma=q^{-1}(-W) in a six-dimensional logarithmic group chart,
# q has a three-dimensional kernel E.  The pullback second form therefore
# has the automatic E radical plus the one radial cone direction.
assert 3 + (2 - second_form.rank()) == 4
assert 5 - second_form.rank() == 4

print("PASS: the cone quotient has Gauss rank one and a one-dimensional extra radical")
print("PASS: its additive translation stabilizer Lie algebra is zero")
print("PASS: the translate hypersurface has radical dimension four in tangent dimension five")
