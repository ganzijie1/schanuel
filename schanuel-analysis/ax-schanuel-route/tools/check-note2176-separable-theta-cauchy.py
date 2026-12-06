from itertools import combinations
from math import gcd, isqrt

import sympy as sp


def determinantal_divisor(M, r):
    g = 0
    for cols in combinations(range(M.cols), r):
        g = gcd(g, abs(int(M[:, cols].det())))
    return g


def audit(B, Q, p):
    assert gcd(Q, p) == 1
    r, K = B.shape
    assert B.rank() == r
    A = B.row_join(B)
    A[:, :K] *= Q
    A[:, K:] *= p
    dB = determinantal_divisor(B, r)
    dA = determinantal_divisor(A, r)
    assert dA == dB
    gram_A = int((A * A.T).det())
    gram_B = int((B * B.T).det())
    assert gram_A == (Q * Q + p * p) ** r * gram_B
    lhs2 = gram_A // (dA * dA)
    rhs2 = (Q * Q + p * p) ** r * gram_B // (dB * dB)
    assert lhs2 == rhs2
    return dA, isqrt(lhs2) if isqrt(lhs2) ** 2 == lhs2 else None


examples = [
    (sp.Matrix([[1, 2, 3], [0, 2, 4]]), 5, 2),
    (sp.Matrix([[2, 0, 4, 6], [0, 3, 6, 9]]), 7, 3),
    (sp.Matrix([[1, 1, 0, 2], [0, 1, 1, 3], [1, 0, 1, 4]]), 11, 4),
]

for data in examples:
    audit(*data)

print("PASS note2176: separable theta convolution preserves the determinantal divisor and pays the exact theta Gram factor")

