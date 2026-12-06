"""Exact finite check for naturality of the three-channel Plucker packet."""
from itertools import combinations
import sympy as sp


def minor(X, rows):
    return sp.det(X.extract(rows, range(3)))


# Rows 0,1,2 are A_0,A_1,A_2 and rows 3,4,5 are B_0,B_1,B_2.
X = sp.Matrix([
    [1, 2, 4], [0, 3, 1], [2, 1, 5],
    [1, 0, 2], [0, 1, 3], [4, 2, 1],
])
W = sp.Matrix([[2, 1, 0], [1, 1, 1], [0, 2, 1]])
assert W.det() != 0
for rows in combinations(range(6), 3):
    assert minor(X * W, rows) == W.det() * minor(X, rows)

# One Grassmann-Plucker relation for Gr(3,6), written with a fixed 2-row I
# and the complementary 4-row set J.
I = (0, 1)
J = (2, 3, 4, 5)
relation = 0
for k, j in enumerate(J):
    rows = tuple(sorted(I + (j,)))
    complementary = tuple(x for x in range(6) if x not in rows)
    relation += (-1) ** k * minor(X, rows) * minor(X, complementary)
assert relation == 0

relation_transformed = 0
for k, j in enumerate(J):
    rows = tuple(sorted(I + (j,)))
    complementary = tuple(x for x in range(6) if x not in rows)
    relation_transformed += (-1) ** k * minor(X * W, rows) * minor(X * W, complementary)
assert relation_transformed == 0

print("three-channel Plucker packet is natural under one common source change: passed")
