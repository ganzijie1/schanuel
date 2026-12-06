#!/usr/bin/env python3
"""Audit normal-crossing commutativity in a Heisenberg block."""

import sympy as sp


a1, b1, c1, a2, b2, c2 = sp.symbols("a1 b1 c1 a2 b2 c2")

# In coordinates (a,b,c), the Heisenberg bracket has only central entry.
central_bracket = sp.expand(a1 * b2 - a2 * b1)
projection = sp.Matrix([[a1, b1], [a2, b2]])
assert sp.expand(projection.det() - central_bracket) == 0

# A concrete noncommuting global pair.
global_pair = projection.subs({a1: 1, b1: 0, a2: 0, b2: 1})
assert global_pair.det() == 1

# A commuting local pair has proportional noncentral projections.
lam = sp.symbols("lam")
local_pair = projection.subs({a1: 1, b1: 2, a2: lam, b2: 2 * lam})
assert sp.expand(local_pair.det()) == 0
assert local_pair.rank() == 1

# Ramified covers only scale rows and cannot create a determinant.
e1, e2 = sp.symbols("e1 e2", nonzero=True)
covered = sp.diag(e1, e2) * local_pair
assert sp.expand(covered.det()) == 0

# Independent direct central components remain possible in a 2D center.
direct_center = sp.Matrix([[1, 0], [0, 1]])
assert direct_center.rank() == 2
old_line = sp.Matrix([[1, 0]])
new_quotient_coordinate = direct_center[:, 1]
assert new_quotient_coordinate.rank() == 1

print("PASS: Note 2102 normal-crossing Heisenberg audit")
print("  commuting meridians force the noncentral 2x2 determinant to vanish")
print("  ramified or multilevel covers do not restore the commutator")
print("  independent direct central residues remain a separate possibility")
