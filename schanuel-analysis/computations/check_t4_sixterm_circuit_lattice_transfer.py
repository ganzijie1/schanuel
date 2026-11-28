#!/usr/bin/env python3
"""Exact certificate for the six-term circuit-lattice transfer gate."""

from fractions import Fraction
from itertools import combinations
from math import gcd


def det(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    n = len(a)
    out = Fraction(1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            out = -out
        p = a[j][j]
        out *= p
        for k in range(j, n):
            a[j][k] /= p
        for i in range(j + 1, n):
            q = a[i][j]
            for k in range(j, n):
                a[i][k] -= q * a[j][k]
    assert out.denominator == 1
    return int(out)


points = [
    (0, 0, 0),
    (1, 0, 0),
    (0, 1, 0),
    (0, 0, 1),
    (1, 1, 0),
    (1, 0, 1),
]
A = [[1] * 6] + [[p[j] for p in points] for j in range(3)]
R = [
    [1, -1, -1, 0, 1, 0],
    [1, -1, 0, -1, 0, 1],
]

# R is in the integral kernel of A.
assert all(sum(A[i][j] * R[k][j] for j in range(6)) == 0
           for i in range(4) for k in range(2))

# Rank(A)=4 and gcd of maximal minors is one, so the quotient has no torsion.
maximal_minors = []
for cols in combinations(range(6), 4):
    maximal_minors.append(det([[A[i][j] for j in cols] for i in range(4)]))
nonzero = [abs(x) for x in maximal_minors if x]
assert nonzero
minor_gcd = 0
for x in nonzero:
    minor_gcd = gcd(minor_gcd, x)
assert minor_gcd == 1

# The displayed kernel basis is primitive: it contains a unimodular 2-minor.
relation_minors = [
    det([[R[i][j] for j in cols] for i in range(2)])
    for cols in combinations(range(6), 2)
]
relation_gcd = 0
for x in relation_minors:
    relation_gcd = gcd(relation_gcd, abs(x))
assert relation_gcd == 1

# Prime exponent matrix: only c4=2 and c5=3 are nontrivial.
E = [
    [0, 0],
    [0, 0],
    [0, 0],
    [0, 0],
    [1, 0],
    [0, 1],
]
C = [[sum(R[i][k] * E[k][j] for k in range(6)) for j in range(2)]
     for i in range(2)]
assert C == [[1, 0], [0, 1]]
assert det(C) == 1

# Direct circuit monomial exponent checks.
coefficients = [1, 1, 1, 1, 2, 3]
def circuit_value(r):
    value = Fraction(1)
    for c, exponent in zip(coefficients, r):
        value *= Fraction(c) ** exponent
    return value

assert circuit_value(R[0]) == 2
assert circuit_value(R[1]) == 3

print({
    "support_rank": 4,
    "circuit_rank": 2,
    "maximal_minor_gcd": minor_gcd,
    "relation_minor_gcd": relation_gcd,
    "comparison": C,
    "comparison_index": abs(det(C)),
    "circuit_values": [str(circuit_value(r)) for r in R],
    "status": "SIXTERM_CIRCUIT_LATTICE_GATE_PASS",
})
