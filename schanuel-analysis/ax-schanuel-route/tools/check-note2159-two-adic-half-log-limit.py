#!/usr/bin/env python3
"""Finite congruence checks for Note 2159's normalized half-log limits."""

from __future__ import annotations


def normalized_unit(r, m, precision=40):
    modulus = 1 << (m + precision)
    total = sum(pow(r, j, modulus) * pow(j, -1, modulus)
                for j in range(1, 1 << m, 2)) % modulus
    assert total % (1 << m) == 0
    return (total >> m) % (1 << precision)


def valuation2_mod(value, precision):
    value %= 1 << precision
    if value == 0:
        return precision
    answer = 0
    while value % 2 == 0:
        value //= 2
        answer += 1
    return answer


for r in range(1, 32, 2):
    previous = normalized_unit(r, 2)
    for m in range(2, 14):
        current = normalized_unit(r, m + 1)
        difference = current - previous
        assert valuation2_mod(difference, 40) >= m - 2
        previous = current

# Stabilization modulo 2^k follows once m exceeds k by a fixed margin.
for r in (1, 3, 5, 7, 11, 15):
    for k in range(2, 11):
        values = [normalized_unit(r, m, k) for m in range(k + 3, k + 7)]
        assert len(set(values)) == 1

print("PASS: Note 2159 normalized half-log convergence and stabilization")

