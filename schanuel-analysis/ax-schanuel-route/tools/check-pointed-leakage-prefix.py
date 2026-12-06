#!/usr/bin/env python3
"""Locate nonpivot source columns and certify their prefix elimination.

This is a finite modular audit of the actual page-jump matrix.  In RREF,
the entries of a nonpivot column are its exact coefficients in the preceding
pivot columns.  The leading-position property also certifies that no future
pivot is used.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ACTUAL = load("check-actual-triangular-jet-modp.py", "pointed_actual")
SHELL = ACTUAL.SHELL


def signed(value, prime: int) -> int:
    value = int(value)
    return value if value <= prime // 2 else value - prime


def page_jump(s: int, n: int, prime: int):
    level = s - n
    raw = []
    row_labels = source_labels = None
    for m in (level, level + 1):
        matrix, row_labels, source_labels = SHELL.page_data(s, m, prime)
        raw.append(matrix)
    B = s * s + 3 * s + 1
    R = 2 * (s + 1) ** 2
    lower_count = B * R
    kernels = [SHELL.residual_boundary_kernel(a, lower_count, prime)
               for a in raw]
    shell = SHELL.quotient_basis(kernels[0], kernels[1], prime)
    boundary = [ACTUAL.normalized_boundary(raw[i], s, level + i,
                                            lower_count, prime)
                for i in range(2)]
    return shell * (boundary[1] - boundary[0]), source_labels


def audit(s: int, n: int, prime: int):
    image, labels = page_jump(s, n, prime)
    reduced, rank = image.rref()
    pivots = [next(j for j in range(image.ncols()) if reduced[i, j])
              for i in range(rank)]
    assert [labels[j] for j in pivots] == ACTUAL.predicted_source_pivots(n, s)

    pivot_set = set(pivots)
    nonzero_nonpivots = []
    for j in range(image.ncols()):
        if j in pivot_set:
            continue
        coefficients = [(labels[pivots[i]], signed(reduced[i, j], prime))
                        for i in range(rank) if reduced[i, j]]
        if not coefficients:
            continue
        # A row whose leading column is p is zero in every column before p.
        # Hence every coefficient of column j uses a strictly earlier pivot.
        assert all(pivots[i] < j for i in range(rank) if reduced[i, j])
        nonzero_nonpivots.append({
            "column": labels[j],
            "column_index": j,
            "preceding_pivot_combination": coefficients,
        })

    return {
        "s": s,
        "n": n,
        "prime": prime,
        "rank": rank,
        "pivot_labels": [labels[j] for j in pivots],
        "first_actual_nonzero_eliminable": (
            nonzero_nonpivots[0] if nonzero_nonpivots else None),
        "nonzero_eliminable_count": len(nonzero_nonpivots),
        "all_nonpivots_use_only_preceding_pivots": True,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pairs", nargs="*", default=["3:3", "4:4", "5:5"])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for pair in args.pairs:
        s, n = map(int, pair.split(":"))
        print(audit(s, n, args.prime), flush=True)
    print("PASS: every actual nonpivot column reduces into preceding Pi pivots")
