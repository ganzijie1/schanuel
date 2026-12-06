#!/usr/bin/env python3
"""Explore the exact LDU factors behind the primitive-wedge pivot ladder."""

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


def factor(s: int):
    matrix, row_keys, column_keys = LADDER.primitive_data(s)
    m = s - 3
    columns = sorted(column_keys, key=lambda key: (key[2], key[1], key[3], key[0]))
    rows = [LADDER.expected_pivot(m, key)[0] for key in columns]
    signs = [LADDER.expected_pivot(m, key)[1] for key in columns]
    row_pos = {key: i for i, key in enumerate(row_keys)}
    col_pos = {key: j for j, key in enumerate(column_keys)}
    A = [[int(matrix[row_pos[r], col_pos[c]]) for c in columns] for r in rows]
    n = len(A)
    L = [[0] * n for _ in range(n)]
    U = [[0] * n for _ in range(n)]
    for k in range(n):
        pivot = A[k][k]
        assert pivot == signs[k]
        L[k][k] = 1
        U[k][k] = pivot
        for i in range(k + 1, n):
            assert A[i][k] % pivot == 0
            L[i][k] = A[i][k] // pivot
        for j in range(k + 1, n):
            U[k][j] = A[k][j]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] -= L[i][k] * U[k][j]
    return rows, columns, signs, L, U


def sparse_rows(keys, factor_matrix, limit=80):
    shown = 0
    for i, row in enumerate(factor_matrix):
        terms = [(keys[j], value) for j, value in enumerate(row[:i]) if value]
        if terms:
            print(keys[i], terms)
            shown += 1
            if shown >= limit:
                break


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("s", type=int, default=5)
    parser.add_argument("--limit", type=int, default=80)
    args = parser.parse_args()
    rows, columns, signs, L, U = factor(args.s)
    print("L below diagonal (row keys; pivot row keys):")
    sparse_rows(rows, L, args.limit)
    print("U above diagonal divided by the signed diagonal (column keys):")
    normalized = [[0] * len(U) for _ in U]
    for i in range(len(U)):
        for j in range(i + 1, len(U)):
            normalized[j][i] = U[i][j] // signs[i]
    sparse_rows(columns, normalized, args.limit)


if __name__ == "__main__":
    main()
