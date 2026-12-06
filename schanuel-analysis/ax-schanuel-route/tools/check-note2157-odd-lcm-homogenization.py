#!/usr/bin/env python3
"""Exact modular checks for Note 2157's odd-prime reduction."""

from __future__ import annotations

import math


def odd_lcm(N):
    answer = 1
    for value in range(1, 2*N, 2):
        answer = math.lcm(answer, value)
    return answer


def cleared_numerator(a, c, N):
    M = 2*N - 1
    L = odd_lcm(N)
    return 2 * sum(
        a**(2*k + 1) * c**(M - (2*k + 1)) * (L // (2*k + 1))
        for k in range(N)
    )


for p in (3, 5, 7, 11):
    for power in range(1, 4):
        M = p**power
        N = (M + 1) // 2
        L = odd_lcm(N)
        kappa = 2 * (L // M)
        assert kappa % p != 0
        for a in range(1, 8):
            if a % p == 0:
                continue
            for c in range(1, 9):
                if math.gcd(a, c) != 1:
                    continue
                actual = cleared_numerator(a, c, N) % p
                expected = (kappa * pow(a, M, p)) % p
                assert actual == expected

# Homogeneous monomials all acquire the same kappa^d factor.
p, kappa, degree = 7, 3, 5
gammas = ((5, 0, 0), (2, 2, 1), (0, 3, 2))
units = (2, 4, 6)
for gamma in gammas:
    value = 1
    for unit, exponent in zip(units, gamma):
        value = value * pow(kappa * unit, exponent, p) % p
    reduced = value * pow(pow(kappa, degree, p), -1, p) % p
    expected = 1
    for unit, exponent in zip(units, gamma):
        expected = expected * pow(unit, exponent, p) % p
    assert reduced == expected

print("PASS: Note 2157 last-term congruence and homogeneous unit removal")

