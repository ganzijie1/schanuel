#!/usr/bin/env python3
"""Checks for Note 2220's Bezout channel lift and packet ledger."""

from math import gcd, log

import sympy as sp


def egcd(a, b):
    if b == 0:
        return (1, 0, a)
    x, y, g = egcd(b, a % b)
    return (y, x - (a // b)*y, g)


# a*Q + b*p = 1 and the restricted channel is exactly Z.
for Q, p in ((3, 2), (5, 7), (11, 4), (17, 29)):
    assert gcd(Q, p) == 1
    a, b, g = egcd(Q, p)
    assert g == 1 and a*Q + b*p == 1
    Z = sp.Matrix([[2, 3, 5], [7, 11, 13]])
    H0, H1 = -b*Z, a*Z
    assert -p*H0 + Q*H1 == Z


# Direct sums multiply determinantal divisors.
Z1 = sp.Matrix([[1, 0, 1], [0, 1, 1]])
Z2 = sp.Matrix([[2, 0, 1], [0, 2, 1]])


def maximal_divisor(matrix):
    from itertools import combinations
    value = 0
    rows = matrix.rows
    for columns in combinations(range(matrix.cols), rows):
        value = gcd(value, abs(int(matrix[:, columns].det())))
    return value


assert maximal_divisor(Z1) == 1
assert maximal_divisor(Z2) == 2
block = sp.diag(Z1, Z2)
assert maximal_divisor(block) == maximal_divisor(Z1)*maximal_divisor(Z2)


# Lowering/raising remain in the prescribed intervals.
for m in range(1, 20):
    assert all(i - r in range(m) for i in range(m) for r in range(i + 1))
    assert all(j + r < 2*m for j in range(m) for r in range(m - j))


eta = 0.14010786762913624
for m in (10, 50, 200, 1000):
    index_cost = m*log(2)
    gain = eta*m*m
    assert index_cost/gain == log(2)/(eta*m)
assert log(2)/(eta*1000) < 0.01

print("note2220 Bezout channel identity and aggregate BPP ledger verified")
