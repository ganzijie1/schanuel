#!/usr/bin/env python3
"""Symbolic checks for Note 2132's gradient/stabilizer lemma."""

from __future__ import annotations

import sympy as sp


x, y, z = sp.symbols("x y z")

# A full-arity polynomial has trivial constant translation stabilizer.
P = x**3 + x * y + y**2 * z + z**3 + 2 * x * z
vx, vy, vz = sp.symbols("vx vy vz")
directional = sp.Poly(vx * sp.diff(P, x) + vy * sp.diff(P, y)
                      + vz * sp.diff(P, z), x, y, z)
equations = list(directional.coeffs())
solution = sp.solve(equations, (vx, vy, vz), dict=True)
assert solution == [{vx: 0, vy: 0, vz: 0}]

# If the stabilizer is nontrivial, a rational linear change removes a variable.
Q = (x + y)**4 + (x + y) * z + z**2
assert sp.expand((sp.diff(Q, x) - sp.diff(Q, y))) == 0
u, v = sp.symbols("u v")
changed = sp.expand(Q.subs({x: (u + v) / 2, y: (u - v) / 2}))
assert v not in changed.free_symbols

# Every nonzero directional derivative drops total degree by at least one.
for polynomial in [P, Q, x**5 + y**3 + z]:
    degree = sp.Poly(polynomial, x, y, z).total_degree()
    for variable in [x, y, z]:
        derivative = sp.diff(polynomial, variable)
        if derivative != 0:
            assert sp.Poly(derivative, x, y, z).total_degree() <= degree - 1

print("PASS: Note 2132 gradient rank and translation stabilizer")
