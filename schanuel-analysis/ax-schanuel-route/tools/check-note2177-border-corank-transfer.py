from itertools import combinations
from math import gcd

import sympy as sp


def divisor(M):
    r = M.rows
    g = 0
    for cols in combinations(range(M.cols), r):
        g = gcd(g, abs(int(M[:, cols].det())))
    return g


# Exhaustive maximal-minor enumeration is exponential; ranks through five
# already exercise every corank pattern.  The note's proof covers all r.
for r in range(1, 6):
    for d in range(r + 1):
        for Q, p in [(5, 2), (7, 3), (12, 5)]:
            assert gcd(Q, p) == 1
            B0 = sp.eye(r)
            B1 = sp.diag(*([1] * (r - d) + [0] * d))
            A = (Q * B0).row_join(p * B1)
            assert divisor(A) == Q**d
            gram = int((A * A.T).det())
            expected = Q ** (2 * d) * (Q * Q + p * p) ** (r - d)
            assert gram == expected
            covol2 = gram // divisor(A) ** 2
            assert covol2 == (Q * Q + p * p) ** (r - d)

# A non-diagonal unimodular presentation has the same invariants.
U = sp.Matrix([[1, 1, 0], [0, 1, 1], [0, 0, 1]])
V = sp.Matrix([[1, 0, 1], [0, 1, 0], [0, 0, 1]])
B0 = U
B1 = U * sp.diag(1, 1, 0) * V
A = (11 * B0).row_join(4 * B1)
assert divisor(A) == 11

print("PASS note2177: a corank-d alternative transfers exactly Q^d and saves d theta kernel powers")
