#!/usr/bin/env python3
"""Checks for Note 2215's bordered Pluecker fixed-kernel lemma."""

from itertools import combinations

import sympy as sp


def maximal_minors(matrix, size):
    rows, columns = matrix.shape
    values = []
    for row_set in combinations(range(rows), size):
        for column_set in combinations(range(columns), size):
            values.append(matrix.extract(row_set, column_set).det())
    return values


# A full-row-rank packet with a fixed two-dimensional kernel.
A = sp.Matrix([
    [1, 0, 2, -1, 3],
    [0, 1, -1, 4, 2],
    [1, 1, 1, 3, 6],
])
assert A.rank() == 3
kernel = A.nullspace()
assert len(kernel) == 2
c = kernel[0]

# Border rows in the row span preserve the entire fixed kernel.
T = sp.Matrix([[2, -1, 3], [-1, 4, 0]])
B = T*A
stacked = A.col_join(B)
assert stacked.rank() == A.rank()
assert all(value == 0 for value in maximal_minors(stacked, 4))
assert B*c == sp.zeros(B.rows, 1)

# A row outside the row span creates a nonzero bordered Pluecker coordinate
# and need not annihilate the fixed kernel.
bad = sp.Matrix([[1, 0, 0, 0, 0]])
bad_stacked = A.col_join(bad)
assert bad_stacked.rank() == 4
assert any(value != 0 for value in maximal_minors(bad_stacked, 4))
assert bad*c != sp.zeros(1, 1)

# One arbitrarily selected square determinant may vanish even when rank
# increases; the complete Pluecker packet is essential.
singular_coordinate = bad_stacked[:, [0, 1, 2, 3]].det()
if singular_coordinate != 0:
    # Find an explicit zero coordinate without assuming its position.
    zero_coordinates = [value for value in maximal_minors(bad_stacked, 4)
                        if value == 0]
    assert zero_coordinates
else:
    assert singular_coordinate == 0
assert bad_stacked.rank() > A.rank()

print("note2215 bordered rank and fixed-kernel preservation verified")
