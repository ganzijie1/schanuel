#!/usr/bin/env python3
"""Trace the earlier pivots contributing to one stable face entry."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import fmpz_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ladder", HERE / "check-primitive-wedge-unit-pivot-ladder.py")
assert SPEC is not None and SPEC.loader is not None
LADDER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(LADDER)


def trace(s, P, beta, x, row_delta, column_delta):
    matrix, rows, columns = LADDER.primitive_data(s)
    m = s - 3
    target_column = (column_delta, beta, P, x)
    pivot_column = (row_delta, beta, P, x)
    target_row, _ = LADDER.expected_pivot(m, pivot_column)
    ordered = sorted(columns, key=lambda key: (key[2], key[1], key[3], key[0]))
    events = []
    for column in ordered:
        # Stop immediately before the target face.  This returns the Schur
        # face entry before any scalar pivot internal to that face.
        if column[2] >= P:
            break
        pivot_row, sign = LADDER.expected_pivot(m, column)
        i, j = rows.index(pivot_row), columns.index(column)
        tr, tc = rows.index(target_row), columns.index(target_column)
        left, right = int(matrix[tr, j]), int(matrix[i, tc])
        if left and right:
            before = int(matrix[tr, tc])
            correction = left * right // sign
            events.append((column, pivot_row, left, right, sign,
                           correction, before, before - correction))
        keep_i = [u for u in range(matrix.nrows()) if u != i]
        keep_j = [v for v in range(matrix.ncols()) if v != j]
        reduced = fmpz_mat(len(keep_i), len(keep_j))
        for ii, old_i in enumerate(keep_i):
            for jj, old_j in enumerate(keep_j):
                reduced[ii, jj] = (matrix[old_i, old_j]
                                   - matrix[old_i, j] * matrix[i, old_j] // sign)
        matrix = reduced
        rows = [rows[u] for u in keep_i]
        columns = [columns[v] for v in keep_j]
    final = int(matrix[rows.index(target_row), columns.index(target_column)])
    return target_row, target_column, events, final


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", type=int)
    parser.add_argument("P", type=int)
    parser.add_argument("beta", type=int)
    parser.add_argument("x", type=int)
    parser.add_argument("row_delta", type=int)
    parser.add_argument("column_delta", type=int)
    args = parser.parse_args()
    row, column, events, final = trace(
        args.s, args.P, args.beta, args.x,
        args.row_delta, args.column_delta)
    print("target", row, column, "final", final)
    for event in events:
        print(event)
