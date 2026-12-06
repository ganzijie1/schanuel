#!/usr/bin/env python3
"""Inspect pivot rows after eliminating the explicit interior Hankel minor."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "tail", HERE / "check-missing-high-tail-sufficiency.py")
assert SPEC is not None and SPEC.loader is not None
TAIL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TAIL)


def select_rows(matrix, indices, prime):
    out = nmod_mat(len(indices), matrix.ncols(), prime)
    for i, old in enumerate(indices):
        for j in range(matrix.ncols()):
            out[i, j] = matrix[old, j]
    return out


def pivot_columns(matrix):
    reduced, rank = matrix.rref()
    return [next(j for j in range(reduced.ncols()) if reduced[i, j])
            for i in range(rank)]


def audit(s, prime):
    D = 2 * s + 1
    B = s * s + 3 * s + 1
    K = s * (s + 1)
    width = 2 * s - 2
    maximum_degree = 2 * s * (s + 2) + 1
    tail_start = 4 * s + 2
    length_floor = (2 * s * s - s + 3) // 2
    missing = []
    for m in range(1, s + 1):
        missing.extend([(2 * s - m, m - 1),
                        (2 * s - m - 1, m - 1)])

    rows = [(alpha, degree)
            for degree in range(tail_start, maximum_degree + 1)
            for alpha in range(degree - (B - 1), degree + 1)]
    row_index = {row: i for i, row in enumerate(rows)}
    labels = [("interior", u, a, 0)
              for u in range(K) for a in range(width)]
    labels.extend(("missing", u, a, r)
                  for u in range(length_floor) for a, r in missing)
    matrix = nmod_mat(len(rows), len(labels), prime)
    for i, (alpha, degree) in enumerate(rows):
        for j, (_kind, u, a, r) in enumerate(labels):
            matrix[i, j] = TAIL.polynomial_entry(
                D, a, r, alpha + u - a, degree, prime)

    base_count = K * width
    base_rows = [row_index[(D - u + b, 2 * D + b)]
                 for u in range(K) for b in range(width)]
    other_rows = [i for i in range(len(rows)) if i not in set(base_rows)]
    base_square = nmod_mat(base_count, base_count, prime)
    for i, old_i in enumerate(base_rows):
        for j in range(base_count):
            base_square[i, j] = matrix[old_i, j]
    assert base_square.det()

    current_on_base = nmod_mat(base_count, len(labels) - base_count, prime)
    for i, old_i in enumerate(base_rows):
        for j in range(len(labels) - base_count):
            current_on_base[i, j] = matrix[old_i, base_count + j]
    coefficients = base_square.inv() * current_on_base

    base_on_other = nmod_mat(len(other_rows), base_count, prime)
    current_on_other = nmod_mat(
        len(other_rows), len(labels) - base_count, prime)
    for i, old_i in enumerate(other_rows):
        for j in range(base_count):
            base_on_other[i, j] = matrix[old_i, j]
        for j in range(len(labels) - base_count):
            current_on_other[i, j] = matrix[old_i, base_count + j]
    residual = current_on_other - base_on_other * coefficients
    pivots = pivot_columns(residual.transpose())
    assert len(pivots) == 2 * s * length_floor
    pivot_labels = [rows[other_rows[i]] for i in pivots]

    by_degree = {}
    for alpha, degree in pivot_labels:
        by_degree.setdefault(degree, []).append(alpha)
    return {"s": s, "rank": len(pivots),
            "degree_slices": [(degree, min(values), max(values), len(values))
                              for degree, values in by_degree.items()]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4])
    parser.add_argument("--prime", type=int, default=1009)
    args = parser.parse_args()
    for order in args.s:
        print(audit(order, args.prime), flush=True)
