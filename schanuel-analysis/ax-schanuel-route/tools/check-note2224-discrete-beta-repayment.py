#!/usr/bin/env python3
"""Checks for Note 2224's discrete beta determinant and denominator repayment."""

from fractions import Fraction
from itertools import combinations
from math import log

import sympy as sp


for M in range(3, 8):
    Q = M + 1
    nodes = [sp.Rational(j, Q) for j in range(1, M + 1)]
    weights = [sp.Rational(j + 1, Q + 1) for j in range(M)]
    moments = [sum(weights[s]*nodes[s]**k for s in range(M))
               for k in range(2*M + 4)]
    for m in range(1, min(4, M) + 1):
        n = 1
        hankel = sp.Matrix(m, m, lambda i, j: moments[n + i + j]).det()
        andreief = sp.Integer(0)
        for subset in combinations(range(M), m):
            term = sp.prod(weights[s]*nodes[s]**n for s in subset)
            term *= sp.prod((nodes[t] - nodes[s])**2
                            for s, t in combinations(subset, 2))
            andreief += term
        assert sp.cancel(hankel - andreief) == 0


rho = (2**0.5 - 1)**2
for m in (10, 30, 100):
    Q = m
    clearing_log = 2*m*(m - 1)*log(Q)
    capacity_log = 2*m*(m - 1)*abs(log(rho))
    if m >= 10:
        assert clearing_log > capacity_log

print("note2224 discrete Andreief identity and denominator repayment verified")
