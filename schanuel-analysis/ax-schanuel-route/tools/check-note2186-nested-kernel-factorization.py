#!/usr/bin/env python3
"""Exact nested-kernel factorization and determinantal-divisor checks."""

from itertools import combinations
from math import gcd

import sympy as sp


def delta(M, rank):
    g = 0
    for rows in combinations(range(M.rows), rank):
        for cols in combinations(range(M.cols), rank):
            g = gcd(g, abs(int(M.extract(rows, cols).det())))
    return g


# An explicit three-layer block matrix with nontrivial lower stars.
Btheta = sp.Matrix([[2, 1], [1, 3]])
BH = sp.Matrix([[3, 1], [2, 5]])
D = sp.Matrix([[7]])
A = Btheta.row_join(sp.zeros(2, 3))
star_h = sp.Matrix([[4, 1], [2, -1]])
A = A.col_join(star_h.row_join(BH).row_join(sp.zeros(2, 1)))
A = A.col_join(sp.Matrix([[2, 3]]).row_join(sp.Matrix([[1, 4]])).row_join(D))
assert A.det() == Btheta.det() * BH.det() * D.det()

# Random-looking integral map: verify the determinantal-divisor splitting
# after passing to a saturated kernel basis via Smith-compatible nullspace.
B = sp.Matrix([[2, 0, 1, 1], [0, 3, 1, -1]])
C = sp.Matrix([[1, 2, 0, 1], [3, 1, 2, 0]])
stacked = B.col_join(C)

# This example has primitive row image and a rank-two saturated kernel.
assert B.rank() == 2 and stacked.rank() == 4
dB = delta(B, 2)
dStack = delta(stacked, 4)

# An explicit saturated integer kernel basis.  The naive common-denominator
# clearing of B.nullspace() has index six and is intentionally not used.
N = sp.Matrix([[-1, 0], [0, -2], [1, 3], [1, -3]])
assert B * N == sp.zeros(2, 2)
content = 0
for minor_rows in combinations(range(N.rows), N.cols):
    content = gcd(content, abs(int(N.extract(minor_rows, range(N.cols)).det())))
assert content == 1
restricted = C * N
dRestricted = abs(int(restricted.det()))
assert dStack == dB * dRestricted

print("PASS note2186: two nested kernels retain theta and Hankel factors and their determinantal divisors multiply exactly")
