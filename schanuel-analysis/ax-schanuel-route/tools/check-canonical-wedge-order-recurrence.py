#!/usr/bin/env python3
"""Audit the exact s -> s+1 recurrence of the canonical wedge kernel."""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import comb, factorial


def kernel(s, r, t, j, a):
    D = 2 * s + 1
    level = 2 * s + 2 + r - j - a
    lower = a + 2 * j - 2 * r + t - 2
    if level < 1 or lower < 0 or lower > D - a:
        return Fraction(0)
    return Fraction(comb(D - a, lower), factorial(level))


def audit(s):
    assert s >= 4
    checks = 0
    # Common columns of orders s and s-1.  We test a larger rectangular row
    # window than either canonical square minor needs.
    for r in range(2 * s - 3):
        for t in range(r + 1):
            for j in range(1, s - 2):
                for a in range(2 * s - 4):
                    old_level = 2 * s + r - j - a
                    # The v=1 chart starts at Hermite level one.  At level
                    # zero the formal factorial recurrence has a boundary
                    # term which is absent from the chart.
                    if old_level < 1:
                        continue
                    lhs = kernel(s, r, t, j, a)
                    rhs = (kernel(s - 1, r, t, j, a)
                           + 2 * kernel(s - 1, r, t - 1, j, a)
                           + kernel(s - 1, r, t - 2, j, a))
                    rhs /= (old_level + 1) * (old_level + 2)
                    assert lhs == rhs
                    checks += 1
    return {"s": s, "exact_recurrence_checks": checks}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[4, 5, 6, 7])
    args = parser.parse_args()
    for value in args.s:
        print(audit(value), flush=True)
