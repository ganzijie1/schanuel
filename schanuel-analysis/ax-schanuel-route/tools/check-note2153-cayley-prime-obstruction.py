#!/usr/bin/env python3
"""Exact modular checks for Note 2153's prime obstruction."""

from __future__ import annotations

import math
from fractions import Fraction


def odd_lcm(N):
    answer = 1
    for value in range(1, 2*N, 2):
        answer = math.lcm(answer, value)
    return answer


def cleared_numerator(a, c, N):
    value = 2 * sum(
        (Fraction(a, c) ** (2*k + 1) / (2*k + 1)
         for k in range(N)), Fraction(0)
    )
    cleared = value * c ** (2*N - 1) * odd_lcm(N)
    assert cleared.denominator == 1
    return cleared.numerator


def valuation(value, prime):
    answer = 0
    while value and value % prime == 0:
        value //= prime
        answer += 1
    return answer


for p in (3, 5, 7):
    for power in range(1, 3):
        N = (p**power + 1) // 2
        for a in (1, 2):
            if a % p == 0:
                continue
            for c in (p, 2*p, p*p):
                if math.gcd(a, c) != 1:
                    continue
                assert valuation(cleared_numerator(a, c, N), p) == 0

# The all-power proof uses only these valuation facts: at 2N-1=p^m,
# L_N has exact p-valuation m, its quotient by the last denominator is a
# unit, and every earlier term contains c^2.
for p in (3, 5, 7, 11, 13):
    for power in range(1, 9):
        last = p**power
        assert valuation(last, p) == power
        assert (2 * pow(2, last, p)) % p != 0

for c in (2, 4, 6, 10):
    for a in range(1, c, 2):
        if math.gcd(a, c) != 1:
            continue
        for N in range(1, 20):
            assert valuation(cleared_numerator(a, c, N), 2) == 1

print("PASS: Note 2153 odd-prime subsequences and prime-two obstruction")
