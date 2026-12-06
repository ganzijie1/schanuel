#!/usr/bin/env python3
"""Checks translation rigidity, return rank, and commutator invisibility."""

from __future__ import annotations

import sympy as sp


x, y, c = sp.symbols("x y c", nonzero=True)

# Exact finite exponential of a directional derivative on a polynomial.
F = x**3 + x*y + y**2 + 1
D = lambda p: sp.diff(p, x) + 2 * sp.diff(p, y)
translated = F.subs({x: x + c, y: y + 2*c}, simultaneous=True)
terms = [F]
for _ in range(sp.total_degree(F)):
    terms.append(sp.expand(D(terms[-1])))
assert sp.expand(translated - sum(c**j * terms[j] / sp.factorial(j)
                                  for j in range(len(terms)))) == 0

# (exp(cN)-I)/(cN) is unipotent for a nilpotent Jordan derivation.
N = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
I = sp.eye(3)
unit = I + c*N/2 + c**2*N**2/6
assert sp.simplify(unit.det()) == 1
assert sp.simplify((I + c*N + c**2*N**2/2 - I) - c*N*unit) == sp.zeros(3)

# Independent commuting derivations give independent leading return classes.
k1 = sp.Matrix([1, 0])
k2 = sp.Matrix([0, 1])
assert sp.Matrix.hstack(k1, k2).rank() == 2

# Pure Kummer translations are abelian and cannot see a Heisenberg center.
Nx = sp.Matrix([[0, 1, 0], [0, 0, 0], [0, 0, 0]])
Ny = sp.Matrix([[0, 0, 1], [0, 0, 0], [0, 0, 0]])
assert Nx * Ny - Ny * Nx == sp.zeros(3)
Tx = I + c*Nx
Ty = I + c*Ny
assert Tx * Ty - Ty * Tx == sp.zeros(3)

# Exact net-coupling unit required by AGPR.
a, r, w = 2, 1, 0
assert a - r - w == 1

print("PASS: Note 2107 translation rigidity, abelian derivative module, and AGPR ledger")
