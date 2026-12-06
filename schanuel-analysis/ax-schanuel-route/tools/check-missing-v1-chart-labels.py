#!/usr/bin/env python3
"""Check that collision residuals enumerate the full missing v=1 chart."""

from __future__ import annotations

import argparse


def full_v1_chart(s: int):
    n = 2 * s - 1
    answer = [(a, 0, 1) for a in range(n + 1)]
    for r in range(1, s):
        answer.extend([(n - r, r, 1), (n - r - 1, r, 1)])
    return answer


def audit(s: int):
    interior = {(a, 0, 1) for a in range(2 * s - 2)}
    missing = set(full_v1_chart(s)) - interior
    collision = {
        label
        for m in range(1, s + 1)
        for label in ((2 * s - m, m - 1, 1),
                      (2 * s - m - 1, m - 1, 1))
    }
    assert missing == collision
    assert len(missing) == 2 * s
    return {"s": s, "missing_columns": sorted(missing)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=list(range(1, 9)))
    args = parser.parse_args()
    for value in args.s:
        print(audit(value))
