#!/usr/bin/env python3
"""Audit v=0 surjectivity onto the expanded terminal support."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "modp", HERE / "check-local-surjectivity-modp.py")
assert SPEC is not None and SPEC.loader is not None
MODP = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODP)


def expected_increments(s):
    return ([2 * s, 2 * s, 1, 1]
            + [value for _ in range(s - 2) for value in (1, 2, 1)]
            + [1, 2, 0, 1])


def audit(s, prime):
    b, _chart, labels, rows, matrix = MODP.modular_matrix(s, prime)
    expanded = [i for i, row in enumerate(rows)
                if ((row[0] in (b - 2, b - 1)
                     and 2 <= row[1] <= 4 * s - 1)
                    or row in ((b - 1, 4 * s), (b - 1, 4 * s + 1)))]
    zero = [i for i in range(len(rows)) if i not in set(expanded)]
    profile = []
    for width in range(1, 3 * s + 3):
        columns = [i for i, label in enumerate(labels)
                   if label[3] == 0 and label[0] >= b - width]
        block = MODP.select_cols(matrix, columns, prime)
        kernel = MODP.select_rows(block, zero, prime).nullspace()[0]
        profile.append((MODP.select_rows(block, expanded, prime)
                        * kernel).rank())
    increments = ([profile[0]]
                  + [profile[i] - profile[i - 1]
                     for i in range(1, len(profile))])
    assert increments == expected_increments(s)
    assert profile[-1] == len(expanded) == 8 * s - 2
    return {"s": s, "dimension": len(expanded),
            "minimal_tail_width": 3 * s + 2,
            "increments": increments}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for value in args.s:
        print(audit(value, args.prime), flush=True)

