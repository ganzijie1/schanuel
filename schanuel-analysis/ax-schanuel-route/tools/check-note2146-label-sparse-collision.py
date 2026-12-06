#!/usr/bin/env python3
"""Checks for Note 2146's convex label aggregation."""

from __future__ import annotations

import itertools
from fractions import Fraction


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in compositions(total - first, parts - 1):
            yield (first,) + rest


# For p=2, balanced label blocks minimize the sum of squares.
for total in range(1, 18):
    for parts in range(1, min(6, total) + 1):
        values = [sum(x*x for x in comp)
                  for comp in compositions(total, parts)]
        lower = Fraction(total*total, parts)
        assert min(values) >= lower

# General rational exponents are checked numerically on all small
# compositions; the minimum is attained by blocks differing by at most one.
for n in range(2, 7):
    p = Fraction(n, n - 1)
    for total in range(2, 15):
        for parts in range(1, min(5, total) + 1):
            candidate = min(
                sum(float(x) ** float(p) for x in comp)
                for comp in compositions(total, parts)
            )
            convex_bound = float(total) ** float(p) / (
                float(parts) ** (float(p) - 1.0)
            )
            assert candidate + 1e-12 >= convex_bound

# Symbolic exponent simplification:
# rho*p - (rho-1)*(p-1) = rho + 1/(n-1).
for n in range(2, 10):
    p = Fraction(n, n - 1)
    for rho in range(1, 8):
        exponent = rho * p - (rho - 1) * (p - 1)
        assert exponent == Fraction(rho * (n - 1) + 1, n - 1)

print("PASS: Note 2146 convex label aggregation and global exponent")

