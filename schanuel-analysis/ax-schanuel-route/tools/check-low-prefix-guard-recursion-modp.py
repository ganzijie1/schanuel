#!/usr/bin/env python3
"""Audit the target-lookahead recursion for the low common-image trace."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "vs_beta", HERE / "check-vs-local-beta-modp.py")
assert SPEC is not None and SPEC.loader is not None
VS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VS)


def guard_profile(s, v, prime):
    B, _chart, labels, rows, matrix = VS.MODP.modular_matrix(s, prime)
    previous_indices = [i for i, label in enumerate(labels) if label[3] < v]
    current_indices = [i for i, label in enumerate(labels) if label[3] == v]
    previous = VS.select_cols(matrix, previous_indices, prime)
    current = VS.select_cols(matrix, current_indices, prime)

    q = s - v
    height = 2 * q + 1
    ferrers = VS.stages(s, v, B)
    first_saturated_q = min(row[0] for row in ferrers[height - 1])
    low_indices = [i for i, row in enumerate(rows)
                   if row[0] < first_saturated_q]
    previous_low = VS.select_rows(previous, low_indices, prime)

    ranks = []
    wall_distance = B - first_saturated_q
    for guard in range(wall_distance + 1):
        window_indices = [i for i, row in enumerate(rows)
                          if row[0] < first_saturated_q + guard]
        relation = VS.hstack(
            VS.select_rows(previous, window_indices, prime),
            VS.neg(VS.select_rows(current, window_indices, prime), prime),
            prime,
        )
        relation_kernel = relation.nullspace()[0]
        projection = nmod_mat(len(previous_indices), relation.ncols(), prime)
        for i in range(len(previous_indices)):
            projection[i, i] = 1
        ranks.append((previous_low * projection * relation_kernel).rank())

    expected_wall_distance = s * (s + 1) - q * (q + 3)
    assert wall_distance == expected_wall_distance
    assert ranks[-1] == 4 * q * (2 * q + 1)
    return {
        "s": s,
        "v": v,
        "q": q,
        "first_saturated_q": first_saturated_q,
        "wall_distance": wall_distance,
        "ranks": ranks,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pairs", nargs="*", default=["2:1", "3:2"])
    parser.add_argument("--prime", type=int, default=1000003)
    args = parser.parse_args()
    profiles = []
    for pair in args.pairs:
        s, v = map(int, pair.split(":"))
        result = guard_profile(s, v, args.prime)
        profiles.append(result)
        print(result, flush=True)

    by_q = {(item["s"], item["q"]): item for item in profiles}
    for item in profiles:
        if item["v"] <= 1:
            continue
        smaller = by_q.get((item["s"] - 1, item["q"]))
        if smaller is None:
            continue
        offset = 2 * item["s"]
        suffix = item["ranks"][offset:]
        print({
            "larger": (item["s"], item["v"]),
            "smaller": (smaller["s"], smaller["v"]),
            "offset": offset,
            "suffix_equals_smaller": suffix == smaller["ranks"],
        }, flush=True)
        assert suffix == smaller["ranks"]

