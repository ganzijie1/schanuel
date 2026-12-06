#!/usr/bin/env python3
"""Exact Smith/covolume audit of the raw multilevel theta row lattice."""

from __future__ import annotations

from itertools import combinations
from math import gcd

import sympy as sp

for Q, p in ((2, 1), (3, 2), (5, 3), (13, 8)):
    assert gcd(Q, p) == 1
    for levels in range(1, 7):
        matrix = sp.zeros(levels, 2*levels)
        for j in range(levels):
            matrix[j, 2*j] = Q
            matrix[j, 2*j+1] = p

        assert matrix*matrix.T == (Q*Q+p*p)*sp.eye(levels)

        divisor = 0
        for columns in combinations(range(2*levels), levels):
            value = abs(int(matrix[:, columns].det()))
            divisor = gcd(divisor, value)
        assert divisor == 1
        assert sp.det(matrix*matrix.T) == (Q*Q+p*p)**levels

        # An explicit saturated kernel basis has the same covolume.
        kernel = sp.zeros(levels, 2*levels)
        for j in range(levels):
            kernel[j, 2*j] = -p
            kernel[j, 2*j+1] = Q
        assert matrix*kernel.T == sp.zeros(levels)
        assert kernel*kernel.T == (Q*Q+p*p)*sp.eye(levels)

print("PASS: raw theta Smith divisor one and exact Q^K kernel covolume")
