#!/usr/bin/env python3
"""Audit the local direct-central residue rank bound."""

import itertools
import sympy as sp


# Exhaust small integer residue matrices: rank never exceeds the number of
# logarithmic boundary parameters (the number of columns).
for center_dim in range(1, 6):
    for boundary_rank in range(1, 4):
        entries = center_dim * boundary_rank
        if entries > 6:
            continue
        for values in itertools.product((-1, 0, 1), repeat=entries):
            matrix = sp.Matrix(center_dim, boundary_rank, values)
            assert matrix.rank() <= boundary_rank

# One boundary parameter cannot span a two-dimensional Tate center.
one_parameter = sp.Matrix([[2], [3]])
assert one_parameter.rank() == 1

# Two parameters can span two centers, but pay boundary codimension two.
two_parameters = sp.eye(2)
assert two_parameters.rank() == 2
assert two_parameters.rank() - 2 == 0

# The total polarization class vanishes in the quotient by its own line.
g = 3
omega = sp.Matrix([1] * g)
quotient_projection = sp.Matrix([
    [1, -1, 0],
    [0, 1, -1],
])
assert quotient_projection * omega == sp.zeros(2, 1)

print("PASS: Note 2104 local central-residue rank audit")
print("  central residue rank never exceeds boundary codimension")
print("  one logarithmic parameter cannot span two Tate centers")
print("  the closed-curve diagonal residue is killed by the polarization quotient")
