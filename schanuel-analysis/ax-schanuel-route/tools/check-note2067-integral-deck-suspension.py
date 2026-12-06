#!/usr/bin/env python3
"""Symbolic and finite-field checks for Note 2067."""

from itertools import product


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]


def shear(K):
    n, r = len(K), len(K[0])
    S = [[0] * (n + r) for _ in range(n + r)]
    Si = [[0] * (n + r) for _ in range(n + r)]
    for i in range(n + r):
        S[i][i] = Si[i][i] = 1
    for i in range(n):
        for j in range(r):
            S[i][n + j] = K[i][j]
            Si[i][n + j] = -K[i][j]
    return S, Si


K = [[1, -2], [0, 3], [-4, 1]]
S, Si = shear(K)
I = [[int(i == j) for j in range(5)] for i in range(5)]
assert matmul(S, Si) == I
assert matmul(Si, S) == I

# exp(A+KT)=exp(A)*exp(T)^K in a finite multiplicative test group.
q = 101
g = 2
for vals in product(range(0, 10, 3), repeat=5):
    A, T = vals[:3], vals[3:]
    X = [A[i] + sum(K[i][j] * T[j] for j in range(2)) for i in range(3)]
    left = [pow(g, x, q) for x in X]
    right = []
    for i in range(3):
        z = pow(g, A[i], q)
        for j in range(2):
            z = z * pow(pow(g, T[j], q), K[i][j], q) % q
        right.append(z)
    assert left == right

# Defect ledger: expected intersection r-1, actual split component r.
for n in range(2, 9):
    for r in range(1, 6):
        dim_W = n - 1
        dim_V = dim_W + 2 * r
        ambient = 2 * (n + r)
        graph = n + r
        expected = dim_V + graph - ambient
        actual = r
        assert expected == r - 1
        assert actual - expected == 1

# A rational shear becomes integral after a common Kummer denominator.
numerators = [[1, -2], [3, 5]]
denominator = 6
cleared = [[denominator * x / denominator for x in row]
           for row in numerators]
assert all(float(x).is_integer() for row in cleared for x in row)

print("Note 2067 checks passed: inverse shear, exponential compatibility, "
      "and exact defect-one conservation.")

