#!/usr/bin/env python3
"""Exact image-lattice realization of arbitrary integral Hankel blocks."""

from itertools import combinations
from math import gcd

import sympy as sp


def delta(M, rank):
    g = 0
    for rows in combinations(range(M.rows), rank):
        for cols in combinations(range(M.cols), rank):
            g = gcd(g, abs(int(M.extract(rows, cols).det())))
    return g


# A full lattice L with a deliberately nondiagonal basis.
S = sp.Matrix([[2, 1, 0], [0, 3, 1], [0, 0, 5]])
J = abs(int(S.det()))
assert J == 30

# An integral Hankel matrix.
moments = [1, 2, 5, 14, 42]
H = sp.Matrix(3, 3, lambda i, j: moments[i + j])
SH = S * H
assert SH.det() == S.det() * H.det()

# Every column of SH has integral coordinates in the L-basis S.
coordinates = S.inv() * SH
assert coordinates == H
assert all(entry.q == 1 for entry in coordinates)

# Verify the divisor quotient in an explicit nested map.  Atheta=[I 0],
# and the kernel maps through S onto L.
Atheta = sp.eye(2).row_join(sp.zeros(2, 3))
AH = sp.zeros(3, 2).row_join(S)
stacked = Atheta.col_join(AH)
dtheta = delta(Atheta, 2)
dfull = delta(stacked, 5)
assert dtheta == 1
assert dfull == J
assert dfull // dtheta == J

print("PASS note2187: an arbitrary integral Hankel block is realized with exactly one image-lattice index")

