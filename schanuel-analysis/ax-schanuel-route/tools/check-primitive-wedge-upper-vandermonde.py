#!/usr/bin/env python3
"""Audit the first-moment Vandermonde law for stable upper entries."""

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
    _row, _column, events, final = TRACE.trace(s, P, beta, x, 0, 1)
    R = 2 * s + 1 if beta == 0 else 2 * s - x
    T = s if beta == 0 else s - x - 1
    regular = (s + x + beta) % 2 == 1
    raw = comb(R + P, P) * 2 * R * (T - P)
    target = 2 * R * (T - 2 * P)
    assert events[0][6] == raw
    assert final == target

    aggregate = {q: 0 for q in range(P)}
    for event in events:
        q = event[0][2]
        assert q < P
        aggregate[q] += event[5]

    def weight(q):
        return comb(P, q) * comb(R, P - q)

    def moment(q):
        return (2 * R * (T - P) + 2 * P * P
                - 2 * (R + P) * q)

    if regular:
        for q in range(P):
            assert aggregate[q] == weight(q) * moment(q)
    else:
        assert aggregate[0] + aggregate[1] == (
            weight(0) * moment(0) + weight(1) * moment(1))
        for q in range(2, P):
            assert aggregate[q] == weight(q) * moment(q)

    full_zero_moment = sum(weight(q) * moment(q) for q in range(P + 1))
    assert full_zero_moment == raw
    assert moment(P) == target
    assert raw - sum(aggregate.values()) == target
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
    return {"s": s, "stable_upper_targets": targets,
            "regular_chains": regular, "exceptional_chains": exceptional}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[5, 6, 7])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
