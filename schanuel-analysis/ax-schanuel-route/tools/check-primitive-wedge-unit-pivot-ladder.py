#!/usr/bin/env python3
"""Audit the closed unit-pivot ladder for the primitive wedge matrix."""

from __future__ import annotations

import argparse
import importlib.util
from math import factorial
from pathlib import Path

from flint import fmpz_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "wedge", HERE / "check-interior-canonical-wedge-minor.py")
assert SPEC is not None and SPEC.loader is not None
WEDGE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(WEDGE)


def primitive_data(s):
    _width, _last, _all_rows, rows, columns, _current = WEDGE.parameters(s)
    rational = WEDGE.rational_matrix(s, rows, columns)
    matrix = fmpz_mat(len(rows), len(columns))
    row_keys = []
    for i, (r, t) in enumerate(rows):
        row_keys.append((t % 2, (r - t) % 2, t // 2, (r - t) // 2))
        L = min(3 * s - 2 - r + t, 2 * s + 1 + t // 2)
        for h, (j, a) in enumerate(columns):
            scale = factorial(L) // factorial(min(a // 2, s - j - 2))
            value = rational[i, h] * scale
            assert value.q == 1
            matrix[i, h] = value.p
    column_keys = []
    for j, a in columns:
        delta = a % 2
        q = a // 2
        c = s - j - 2
        if q <= c:
            column_keys.append((delta, 0, q, c - q))
        else:
            column_keys.append((delta, 1, c, q - c - 1))
    return matrix, row_keys, column_keys


def expected_pivot(m, column_key):
    delta, beta, P, x = column_key
    ell = m - P
    assert 0 <= x <= ell
    if P == 0:
        if beta == 0:
            return (delta, 0, (m - x) % 2, (m - x) // 2), 1
        if x == m:
            return (delta, 1, 0, m), 1
        return (delta, 0, (m + x + 1) % 2, (m + x + 1) // 2), 1
    if P == 1:
        if beta == 0:
            row = (delta, 1, (ell - x) % 2, (ell - x) // 2)
            sign = (-1) ** (ell + x + 1)
        else:
            row = (delta, 1, (ell + x + 1) % 2,
                   (ell + x + 1) // 2)
            sign = (-1) ** (ell + x)
        return row, sign
    if beta == 0:
        return (delta, (ell - x) % 2, P, (ell - x) // 2), 1
    return (delta, (ell + x + 1) % 2, P,
            (ell + x + 1) // 2), 1


def permutation_sign(permutation):
    inversions = sum(permutation[i] > permutation[j]
                     for i in range(len(permutation))
                     for j in range(i + 1, len(permutation)))
    return -1 if inversions % 2 else 1


def audit(s):
    matrix, row_keys, column_keys = primitive_data(s)
    original_rows = list(row_keys)
    original_columns = list(column_keys)
    m = s - 3
    pivot_rows = []
    pivot_columns = []
    signs = []

    ordered_columns = sorted(
        original_columns, key=lambda key: (key[2], key[1], key[3], key[0]))
    for expected_column in ordered_columns:
        expected_row, expected_sign = expected_pivot(m, expected_column)
        i = row_keys.index(expected_row)
        j = column_keys.index(expected_column)
        pivot = int(matrix[i, j])
        assert pivot == expected_sign
        pivot_rows.append(original_rows.index(expected_row))
        pivot_columns.append(original_columns.index(expected_column))
        signs.append(pivot)

        remaining_rows = [r for r in range(matrix.nrows()) if r != i]
        remaining_columns = [c for c in range(matrix.ncols()) if c != j]
        reduced = fmpz_mat(len(remaining_rows), len(remaining_columns))
        for ii, old_i in enumerate(remaining_rows):
            for jj, old_j in enumerate(remaining_columns):
                reduced[ii, jj] = (matrix[old_i, old_j]
                                   - matrix[old_i, j]
                                   * matrix[i, old_j] // pivot)
        matrix = reduced
        row_keys = [row_keys[r] for r in remaining_rows]
        column_keys = [column_keys[c] for c in remaining_columns]

    assert matrix.nrows() == matrix.ncols() == 0
    negative_pivots = sum(sign < 0 for sign in signs)
    assert negative_pivots == 2 * (s - 3)
    assert signs.count(-1) % 2 == 0
    determinant_sign = (permutation_sign(pivot_rows)
                        * permutation_sign(pivot_columns))
    assert determinant_sign == (-1) ** ((s - 1) // 2)
    return {
        "s": s,
        "unit_pivots": len(signs),
        "negative_pivots": negative_pivots,
        "pivot_product": 1,
        "determinant_sign": determinant_sign,
        "closed_ladder_verified": True,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[3, 4, 5, 6, 7])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
