#!/usr/bin/env python3
"""Audit terminal controllability separately on levels v=0 and v=1."""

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
            + [1, 1])


def cumulative(values):
    answer = []
    total = 0
    for value in values:
        total += value
        answer.append(total)
    return answer


def level_profile(s, level, prime, matrix_data, kill_high=False):
    b, _chart, labels, rows, matrix = matrix_data
    low = [i for i, row in enumerate(rows) if row[0] < b - 2]
    if kill_high:
        low += [i for i, row in enumerate(rows)
                if row[0] in (b - 2, b - 1) and row[1] > 4 * s - 1]
    terminal = [i for i, row in enumerate(rows)
                if row[0] in (b - 2, b - 1)
                and 2 <= row[1] <= 4 * s - 1]
    profile = []
    for width in range(1, 3 * s + 2):
        columns = [i for i, label in enumerate(labels)
                   if label[3] == level and label[0] >= b - width]
        block = MODP.select_cols(matrix, columns, prime)
        low_kernel = MODP.select_rows(block, low, prime).nullspace()[0]
        rank = (MODP.select_rows(block, terminal, prime)
                * low_kernel).rank()
        profile.append(rank)
        if rank == len(terminal):
            break
    return profile, len(terminal)


def audit(s, prime):
    data = MODP.modular_matrix(s, prime)
    v0, target = level_profile(s, 0, prime, data)
    v1, target_again = level_profile(s, 1, prime, data)
    v0_supported, _ = level_profile(s, 0, prime, data, kill_high=True)
    v1_supported, _ = level_profile(s, 1, prime, data, kill_high=True)
    expected_v0 = cumulative(expected_increments(s))
    assert target == target_again == 8 * s - 4
    assert v0 == expected_v0
    assert v1 == [0] + expected_v0
    assert v0_supported[-1] == target
    assert v1_supported[-1] == target - 2
    return {
        "s": s,
        "target_dimension": target,
        "v0_minimal_tail_width": len(v0),
        "v1_minimal_tail_width": len(v1),
        "v0_profile": v0,
        "v1_is_delayed_v0_profile": True,
        "v0_high_tail_free_rank": v0_supported[-1],
        "v1_high_tail_free_rank": v1_supported[-1],
        "v1_high_tail_defect": 2,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for value in args.s:
        print(audit(value, args.prime), flush=True)
