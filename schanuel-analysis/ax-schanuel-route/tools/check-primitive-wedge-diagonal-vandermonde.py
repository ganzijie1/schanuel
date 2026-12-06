#!/usr/bin/env python3
"""Audit the Vandermonde dependency law for stable diagonal pivots."""

from __future__ import annotations

import argparse
import importlib.util
from math import comb
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "trace", HERE / "explore-primitive-wedge-pivot-dependencies.py")
assert SPEC is not None and SPEC.loader is not None
TRACE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TRACE)


def audit_target(s, P, beta, x):
    _row, _column, events, final = TRACE.trace(s, P, beta, x, 0, 0)
    R = 2 * s + 1 if beta == 0 else 2 * s - x
    regular = (s + x + beta) % 2 == 1
    assert final == 1
    assert len(events) == P
    assert events[0][6] == comb(R + P, P)
    corrections = []
    for q, event in enumerate(events):
        column, _pivot_row, left, right, sign, correction, _before, _after = event
        assert column[0] == 0 and column[1] == beta
        assert column[2] == q and column[3] == x
        effective_right = right // sign
        if regular or q >= 2:
            expected_left = comb(P, q)
            expected_right = comb(R, P - q)
        elif q == 0:
            expected_left = 1
            expected_right = comb(R + 1, P)
        else:
            expected_left = P - 1
            expected_right = comb(R, P - 1)
        assert (left, effective_right) == (expected_left, expected_right)
        assert correction == expected_left * expected_right
        corrections.append(correction)
    assert comb(R + P, P) - sum(corrections) == 1
    return regular


def audit(s):
    regular = exceptional = targets = 0
    for P in range(2, s - 2):
        ell = s - 3 - P
        for beta in range(2):
            for x in range(ell + 1):
                if audit_target(s, P, beta, x):
                    regular += 1
                else:
                    exceptional += 1
                targets += 1
    return {"s": s, "stable_diagonal_targets": targets,
            "regular_chains": regular, "exceptional_chains": exceptional}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[5, 6, 7])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
