#!/usr/bin/env python3
"""Exact checks for the consecutive rational-grid confluent determinant."""

from __future__ import annotations

from math import factorial, gcd, log, pi

import sympy as sp


h = sp.symbols("h", nonzero=True)


def check_profile(multiplicities: tuple[int, ...]) -> None:
    """Verify det((1+jh)^k z_m^j) against the closed product."""
    nodes = sp.symbols(f"z0:{len(multiplicities)}", nonzero=True)
    columns = [
        (block, k)
        for block, multiplicity in enumerate(multiplicities)
        for k in range(multiplicity)
    ]
    size = len(columns)
    matrix = sp.Matrix(
        [
            [(1 + j * h) ** k * nodes[block] ** j for block, k in columns]
            for j in range(size)
        ]
    )
    determinant = sp.factor(matrix.det())

    expected = sp.Integer(1)
    for block, multiplicity in enumerate(multiplicities):
        triangular = multiplicity * (multiplicity - 1) // 2
        expected *= h ** triangular * nodes[block] ** triangular
        for k in range(multiplicity):
            expected *= factorial(k)
    for left in range(len(multiplicities)):
        for right in range(left + 1, len(multiplicities)):
            expected *= (nodes[right] - nodes[left]) ** (
                multiplicities[left] * multiplicities[right]
            )
    assert sp.simplify(determinant - expected) == 0

    within = sum(d * (d - 1) // 2 for d in multiplicities)
    cross = sum(
        multiplicities[i] * multiplicities[j]
        for i in range(len(multiplicities))
        for j in range(i + 1, len(multiplicities))
    )
    assert within + cross == size * (size - 1) // 2


for profile in ((1,), (2,), (3,), (1, 1), (2, 1), (1, 2), (2, 2), (3, 1)):
    check_profile(profile)


# Direct numerical comparison with the exponential formula.
lambdas = [sp.Rational(1, 3), sp.Rational(7, 5)]
multiplicities = [2, 1]
Q = 17
columns = [
    (block, k)
    for block, multiplicity in enumerate(multiplicities)
    for k in range(multiplicity)
]
evaluation = sp.Matrix(
    [
        [
            (1 + sp.Rational(j, Q)) ** k
            * sp.exp(lambdas[block] * (1 + sp.Rational(j, Q)))
            for block, k in columns
        ]
        for j in range(len(columns))
    ]
)
z = [sp.exp(value / Q) for value in lambdas]
closed = sp.exp(sum(d * value for d, value in zip(multiplicities, lambdas)))
for block, d in enumerate(multiplicities):
    u = d * (d - 1) // 2
    closed *= sp.Rational(1, Q) ** u * z[block] ** u
    for k in range(d):
        closed *= factorial(k)
closed *= (z[1] - z[0]) ** (multiplicities[0] * multiplicities[1])
assert abs(complex(sp.N(evaluation.det() - closed, 50))) < 1e-40


# The simple modulus threshold prevents every nonzero 2*pi*i collision.
frequency_differences = [1 + 2j, -3j, 4 - 1j]
threshold = max(abs(value) for value in frequency_differences) / (2 * pi)
integer_Q = int(threshold) + 1
assert integer_Q > threshold
for value in frequency_differences:
    assert abs(value / integer_Q) < 2 * pi


# Rational-height and packet-degree ledgers.
for Q in (5, 17, 101):
    for sample_count in (2, 5, 11):
        for j in range(sample_count):
            numerator = Q + j
            denominator = Q
            common = gcd(numerator, denominator)
            reduced_height = max(numerator // common, denominator // common)
            assert reduced_height <= Q + sample_count - 1
            assert log(reduced_height) <= log(Q + sample_count)
        n = 3
        degree_v = 7
        packet_union_bound = sample_count * degree_v * (Q + sample_count) ** n
        assert packet_union_bound >= sample_count * degree_v * Q**n

print("PASS: exact confluent Vandermonde products hold for all tested profiles")
print("PASS: the total Q exponent equals N(N-1)/2 in the confluent limit")
print("PASS: the explicit modulus threshold excludes root collisions")
print("PASS: rational heights and packet degree bounds obey the stated ledger")
