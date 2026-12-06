#!/usr/bin/env python3
"""Check the first exact border of the reciprocal-factorial wall model.

This audits the model factor isolated in Note 1135.  It deliberately does
not claim that the actual D-Toeplitz/Ferrers Schur matrix has already been
identified with this kernel.
"""

from __future__ import annotations

import argparse
import math
from fractions import Fraction


def entry(r: int, c: int) -> Fraction:
    return Fraction(1, math.factorial(r + c))


def det2(r0: int, r1: int, c0: int, c1: int) -> Fraction:
    return (entry(r0, c0) * entry(r1, c1)
            - entry(r0, c1) * entry(r1, c0))


def audit(limit: int):
    reports = []
    for a in range(limit + 1):
        actual = det2(a, a + 1, 0, 1)
        expected = Fraction(
            -1,
            (a + 2) * (a + 1) ** 2 * math.factorial(a) ** 2,
        )
        assert actual == expected
        reports.append({"a": a, "factor": str(actual)})

    checked = 0
    for r0 in range(limit + 1):
        for r1 in range(r0 + 1, limit + 2):
            for c0 in range(limit + 1):
                for c1 in range(c0 + 1, limit + 2):
                    assert det2(r0, r1, c0, c1) < 0
                    checked += 1
    return reports, checked


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=8)
    args = parser.parse_args()
    reports, checked = audit(args.limit)
    print(reports)
    print({"strict_order_two_borders": checked})
    print("PASS: first model border is -1/2 and every order-two factor is negative")
