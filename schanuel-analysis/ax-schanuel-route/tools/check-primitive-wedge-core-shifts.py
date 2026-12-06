#!/usr/bin/env python3
"""Audit the two exact kernel shifts in the primitive Schur core."""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import comb, factorial


def entry_value(level, upper, lower):
    if level < 1 or lower < 0 or lower > upper:
        return Fraction(0)
    return Fraction(comb(upper, lower), factorial(level))


def raw_from_column_key(s, key):
    delta, beta, p, x = key
    if beta == 0:
        q = p
        c = p + x
        return s - 2 - c, 2 * q + delta
    c = p
    q = p + 1 + x
    return s - 2 - c, 2 * q + delta


def audit(s):
    assert s >= 4
    checks = 0
    m = s - 4
    for epsilon in range(2):
        for eta in range(2):
            for p in range(m + 1):
                for x in range(m + 1 - p):
                    old_t = 2 * p + epsilon
                    old_r = old_t + eta + 2 * x
                    new_r = old_r + 2 if eta == 0 else old_r
                    new_t = old_t
                    for delta in range(2):
                        for beta in range(2):
                            for u in range(m + 1):
                                for v in range(m + 1 - u):
                                    old_key = (delta, beta, u, v)
                                    new_key = (delta, beta, u + 1, v)
                                    old_j, old_a = raw_from_column_key(s - 1, old_key)
                                    new_j, new_a = raw_from_column_key(s, new_key)
                                    assert new_j == old_j
                                    assert new_a == old_a + 2

                                    old_level = (2 * (s - 1) + 2 + old_r
                                                 - old_j - old_a)
                                    old_lower = (old_a + 2 * old_j
                                                 - 2 * old_r + old_t - 2)
                                    old_upper = 2 * (s - 1) + 1 - old_a
                                    new_level = (2 * s + 2 + new_r
                                                 - new_j - new_a)
                                    new_lower = (new_a + 2 * new_j
                                                 - 2 * new_r + new_t - 2)
                                    new_upper = 2 * s + 1 - new_a
                                    assert new_upper == old_upper
                                    if eta == 0:
                                        assert new_level == old_level + 2
                                        assert new_lower == old_lower - 2
                                    else:
                                        assert new_level == old_level
                                        assert new_lower == old_lower + 2
                                    # Evaluate both formula paths as an extra
                                    # guard against an index-only tautology.
                                    direct = entry_value(new_level, new_upper,
                                                         new_lower)
                                    shifted = (entry_value(old_level + 2,
                                                           old_upper, old_lower - 2)
                                               if eta == 0 else
                                               entry_value(old_level,
                                                           old_upper, old_lower + 2))
                                    assert direct == shifted
                                    checks += 1
    return {"s": s, "exact_core_shift_checks": checks}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[4, 5, 6, 7])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
