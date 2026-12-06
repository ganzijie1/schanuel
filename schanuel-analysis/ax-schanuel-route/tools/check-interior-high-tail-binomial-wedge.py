#!/usr/bin/env python3
"""Audit the canonical high-tail binomial wedge of Note 1215.

Compare the defining polynomial-column generator used by the exact
slope-Popov compression with the closed binomial formula of Note 1215.
"""

from __future__ import annotations

import argparse
import importlib.util
from math import comb, factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "compressed", HERE / "check-slope-popov-compressed-attachment.py")
assert SPEC is not None and SPEC.loader is not None
COMP = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(COMP)


def closed_entry(s, alpha, degree, u, a, prime):
    """Formula (5), reduced modulo ``prime``."""
    D = 2 * s + 1
    level = alpha + u - a
    if level < 1:
        return 0
    lower = degree - 2 * level - a
    if lower < 0 or lower > D - a:
        return 0
    return (comb(D - a, lower)
            * pow(factorial(level) % prime, -1, prime)) % prime


def defining_entry(s, alpha, degree, u, a, prime):
    """Entry from the defining polynomial-column constructor."""
    D = 2 * s + 1
    level = alpha + u - a
    if level < 1:
        return 0
    column = COMP.polynomial_column(D, a, 0, 2 * level, [degree], prime)
    return (int(column[0, 0])
            * pow(factorial(level) % prime, -1, prime)) % prime


def audit(s, prime, max_r=None):
    if max_r is None:
        max_r = 2 * s + 2
    D = 2 * s + 1
    K = s * (s + 1)
    alpha0 = -(s - 2) * (s + 1)
    tail0 = 4 * s + 2
    comparisons = 0

    # Check every terminal-window source and every interior type, not just
    # the entries that later become the paired diagonal.
    for r in range(max_r + 1):
        alpha = alpha0 + r
        for t in range(r + 1):
            degree = tail0 + t
            for u in range(K - max(s - 2, 0), K + 1):
                for a in range(2 * s - 2):
                    actual = defining_entry(s, alpha, degree, u, a, prime)
                    expected = closed_entry(s, alpha, degree, u, a, prime)
                    assert actual == expected
                    comparisons += 1

    substitutions = 0
    for ell in range(max(s - 2, 0)):
        for p in range(s - 2 - ell):
            for r in range(max_r + 1):
                alpha = alpha0 + r
                current_a = 2 * ell + 2 + 2 * p
                old_a = 2 * p
                current_level = alpha + K - current_a
                old_level = alpha + (K - ell - 1) - old_a
                assert current_level == 2 * s - 2 * ell - 2 * p + r
                assert old_level == 2 * s + 1 - ell - 2 * p + r
                for t in range(r + 1):
                    current_lower = (tail0 + t
                                     - 2 * current_level - current_a)
                    old_lower = tail0 + t - 2 * old_level - old_a
                    assert current_lower == old_lower
                    assert current_lower == 2 * ell + 2 * p - 2 * r + t
                    substitutions += 1

    # Every v=0 chart polynomial has degree at most 2D-1=4s+1, so the
    # rows beginning at tail0=2D are literal quotient rows.
    assert tail0 == 2 * D
    return {
        "s": s,
        "max_r": max_r,
        "entry_comparisons": comparisons,
        "substitution_checks": substitutions,
        "raw_tail_starts_at": tail0,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4, 5])
    parser.add_argument("--prime", type=int, default=1000003)
    parser.add_argument("--max-r", type=int)
    args = parser.parse_args()
    for value in args.s:
        print(audit(value, args.prime, args.max_r), flush=True)
