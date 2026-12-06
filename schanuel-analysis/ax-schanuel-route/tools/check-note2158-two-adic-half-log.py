#!/usr/bin/env python3
"""Exact checks for Note 2158's prime-two trichotomy."""

from __future__ import annotations

import math


def odd_lcm_from_M(M):
    answer = 1
    for j in range(1, M + 1, 2):
        answer = math.lcm(answer, j)
    return answer


def B(a, c, m):
    M = 2**m - 1
    L = odd_lcm_from_M(M)
    return sum(a**j * c**(M-j) * (L // j)
               for j in range(1, M + 1, 2))


def valuation2(value):
    answer = 0
    while value and value % 2 == 0:
        value //= 2
        answer += 1
    return answer


for m in range(2, 10):
    for a, c in ((1, 2), (3, 4), (5, 6)):
        assert math.gcd(a, c) == 1
        assert valuation2(B(a, c, m)) == 0

    for a, c in ((2, 1), (4, 3), (6, 5), (8, 7)):
        assert math.gcd(a, c) == 1
        assert valuation2(B(a, c, m)) == valuation2(a)

    for a, c in ((1, 1), (3, 1), (1, 3), (5, 7), (7, 9)):
        assert math.gcd(a, c) == 1
        assert valuation2(B(a, c, m)) >= m

# Directly check the induction congruence for all odd residues in a window.
for m in range(2, 11):
    modulus = 2**m
    for r in range(1, 32, 2):
        total = sum(pow(r, j, modulus) * pow(j, -1, modulus)
                    for j in range(1, 2**m, 2))
        assert total % modulus == 0

print("PASS: Note 2158 two-adic parity trichotomy and half-log congruence")

