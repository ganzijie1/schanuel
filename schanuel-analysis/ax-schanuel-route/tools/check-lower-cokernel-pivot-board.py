#!/usr/bin/env python3
"""Report row-first RREF pivots of the raw lower Toeplitz cokernel.

This is a diagnostic for term orders, not an all-page rank proof.  In
particular page four exhibits the first internal hole in the apparent
Ferrers board.
"""

from __future__ import annotations

import argparse
import importlib.util
from collections import defaultdict
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "residual", HERE / "check-residual-kernel-shell-labels.py")
assert SPEC is not None and SPEC.loader is not None
RESIDUAL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(RESIDUAL)


def audit(page: int):
    matrix, row_labels, _ = RESIDUAL.page_data(page, 0)
    width = page * page + 3 * page + 1
    rank = 2 * (page + 1) ** 2
    lower_size = width * rank
    lower = RESIDUAL.row_slice(matrix, 0, lower_size)
    nullspace, nullity = lower.transpose().nullspace()
    kernel = nmod_mat(
        [[nullspace[i, j] for i in range(lower_size)]
         for j in range(nullity)],
        RESIDUAL.PRIME,
    )
    kernel = RESIDUAL.row_basis(kernel)
    pivots = RESIDUAL.pivot_columns(kernel)

    by_radial = defaultdict(list)
    for pivot in pivots:
        q, deficit, layer = row_labels[pivot]
        assert layer == "lower"
        by_radial[q].append(deficit)

    profile = []
    all_holes = []
    for q, deficits in sorted(by_radial.items()):
        holes = [d for d in range(min(deficits), max(deficits) + 1)
                 if d not in deficits]
        profile.append((q, len(deficits), min(deficits), max(deficits)))
        all_holes.extend((q, d) for d in holes)

    expected_defect = page * (page + 1) * (
        3 * page * page + 8 * page + 7) // 3
    assert nullity == expected_defect
    if page <= 3:
        assert not all_holes
    if page == 4:
        assert all_holes == [(12, 24)]
    return {
        "page": page,
        "nullity": nullity,
        "profile": profile,
        "internal_holes": all_holes,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3, 4])
    args = parser.parse_args()
    for page in args.pages:
        print(audit(page), flush=True)
    print("PASS: row-first lower-cokernel pivot boards audited")
