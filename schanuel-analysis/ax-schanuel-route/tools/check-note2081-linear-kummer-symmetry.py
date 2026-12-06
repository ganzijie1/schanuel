#!/usr/bin/env python3
"""Jordan-orbit models for the linear Kummer classification in Note 2081."""

import sympy as sp

X, Y, t = sp.symbols("X Y t")

# One-dimensional torus orbit with coprime weights P,Q.
for P, Q in [(1, 2), (2, 3), (3, 5)]:
    gamma = sp.Integer(7)
    curve = X**P-gamma*Y**Q
    # The action (X,Y)->(u^Q X,u^P Y) preserves the binomial.
    u = sp.Integer(2)
    transformed = sp.expand(curve.subs({X: u**Q*X, Y: u**P*Y}))
    assert sp.expand(transformed-u**(P*Q)*curve) == 0

# Unipotent Jordan action preserves affine lines parallel to im N.
M = sp.Matrix([[1, 1], [0, 1]])
point = sp.Matrix([sp.Integer(3), sp.Integer(5)])
orbit = M**3*point
assert orbit == sp.Matrix([18, 5])
assert orbit[1] == point[1]

# Scalar times unipotent: a generic orbit uses both scaling and translation,
# while the eigenline Y=0 remains invariant.
Ms = sp.Matrix([[2, 2], [0, 2]])
v = sp.Matrix([X, 0])
assert Ms*v == sp.Matrix([2*X, 0])

# Finite-order integral symmetry cannot fix a Q-independent formal pair
# unless it is the identity: record the kernel ranks for standard examples.
finite = [
    sp.Matrix([[0, -1], [1, 0]]),
    sp.Matrix([[0, -1], [1, -1]]),
    -sp.eye(2),
]
for A in finite:
    assert A != sp.eye(2)
    assert (A-sp.eye(2)).rank() >= 1

print("Note 2081 checks passed: torus-weight binomials, unipotent line "
      "orbits, invariant eigenlines, and finite-order fixed-space ledger.")
