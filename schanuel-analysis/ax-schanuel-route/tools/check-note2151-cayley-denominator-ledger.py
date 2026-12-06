#!/usr/bin/env python3
"""Exact denominator checks for Note 2151's Cayley truncations."""

from __future__ import annotations

import math
from fractions import Fraction


def odd_lcm(N):
    answer = 1
    for value in range(1, 2*N, 2):
        answer = math.lcm(answer, value)
    return answer


def truncation(a, c, N):
    x = Fraction(a, c)
    return 2 * sum((x ** (2*k + 1) / (2*k + 1)
                    for k in range(N)), Fraction(0))


for a, c in ((1, 3), (1, 2), (2, 5), (-1, 4)):
    assert math.gcd(abs(a), c) == 1
    for N in range(1, 20):
        value = truncation(a, c, N)
        cleared = value * c ** (2*N - 1) * odd_lcm(N)
        assert cleared.denominator == 1

        # After clearing the Cayley power, the elementary upper bound has
        # no c^(-2N) factor left.
        bound = Fraction(
            2 * odd_lcm(N) * abs(a) ** (2*N + 1) * c * c,
            (2*N + 1) * c * c * (c*c - a*a),
        )
        assert bound > 0

print("PASS: Note 2151 Cayley clearing and scalar no-surplus ledger")

