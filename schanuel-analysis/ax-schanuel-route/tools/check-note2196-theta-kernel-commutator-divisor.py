#!/usr/bin/env python3
"""Exact determinantal-divisor reduction for Note 2196."""

from itertools import combinations
from math import gcd

import sympy as sp


def divisor(matrix, rank):
    value = 0
    for rows in combinations(range(matrix.rows), rank):
        for columns in combinations(range(matrix.cols), rank):
            value = gcd(value, abs(int(matrix.extract(rows, columns).det())))
    return value


for Q, p in ((2, 1), (3, 2), (5, 3)):
    for K, m in ((2, 1), (3, 1), (3, 2), (4, 2)):
        R = sp.zeros(K, 2*K)
        for j in range(K):
            R[j, 2*j] = Q
            R[j, 2*j + 1] = p

        # Deterministic nonseparable test channels.
        H0 = sp.Matrix(m, K, lambda i, j: (i + 1)*(j + 2) + (i == j))
        H1 = sp.Matrix(m, K, lambda i, j: (i + 2)*(j + 1) - (i + j == K))
        H = sp.zeros(m, 2*K)
        for j in range(K):
            H[:, 2*j] = H0[:, j]
            H[:, 2*j + 1] = H1[:, j]

        combined = R.col_join(H)
        D = Q*H1 - p*H0
        assert divisor(R, K) == 1
        assert divisor(combined, K + m) == divisor(D, m)

        kernel = sp.zeros(2*K, K)
        for j in range(K):
            kernel[2*j, j] = -p
            kernel[2*j + 1, j] = Q
        assert R*kernel == sp.zeros(K, K)
        assert H*kernel == D

print("note2196 theta-kernel commutator divisor checks passed")
