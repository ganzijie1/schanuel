#!/usr/bin/env python3
"""Audit the canonical unit border and its Schur-core recurrence."""

from __future__ import annotations

import argparse
import importlib.util
from math import factorial
from pathlib import Path

from flint import fmpq_mat, fmpz_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "wedge", HERE / "check-interior-canonical-wedge-minor.py")
assert SPEC is not None and SPEC.loader is not None
WEDGE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(WEDGE)


def permutation_sign(permutation):
    inversions = sum(permutation[i] > permutation[j]
                     for i in range(len(permutation))
                     for j in range(i + 1, len(permutation)))
    return -1 if inversions % 2 else 1


def primitive_data(s):
    _width, _last, _all_rows, rows, columns, _current = WEDGE.parameters(s)
    rational = WEDGE.rational_matrix(s, rows, columns)
    primitive = fmpz_mat(len(rows), len(columns))
    row_keys = []
    for i, (r, t) in enumerate(rows):
        row_keys.append((t % 2, (r - t) % 2, t // 2, (r - t) // 2))
        L = min(3 * s - 2 - r + t, 2 * s + 1 + t // 2)
        row_scale = factorial(L)
        for h, (j, a) in enumerate(columns):
            column_scale = factorial(min(a // 2, s - j - 2))
            value = rational[i, h] * row_scale / column_scale
            assert value.q == 1
            primitive[i, h] = value.p

    column_keys = []
    for j, a in columns:
        delta = a % 2
        q = a // 2
        c = s - j - 2
        if q <= c:
            column_keys.append((delta, 0, q, c - q))
        else:
            column_keys.append((delta, 1, c, q - c - 1))
    return primitive, row_keys, column_keys


def submatrix(matrix, rows, columns, rational=False):
    out = (fmpq_mat(len(rows), len(columns)) if rational
           else fmpz_mat(len(rows), len(columns)))
    for i, old_i in enumerate(rows):
        for j, old_j in enumerate(columns):
            out[i, j] = matrix[old_i, old_j]
    return out


def border_indices(s, row_keys, column_keys):
    labels = ([(delta, 0, x) for x in range(s - 3, -1, -1)
               for delta in range(2)]
              + [(delta, 1, x) for x in range(s - 2)
                 for delta in range(2)])
    border_rows = []
    border_columns = []
    for delta, beta, x in labels:
        border_columns.append(column_keys.index((delta, beta, 0, x)))
        if beta == 0:
            key = (delta, 0, s - 3 - x, 0)
        else:
            key = (delta, 1, s - 3 - x, x)
        border_rows.append(row_keys.index(key))
    return border_rows, border_columns


def audit(s):
    primitive, row_keys, column_keys = primitive_data(s)
    border_rows, border_columns = border_indices(s, row_keys, column_keys)
    border = submatrix(primitive, border_rows, border_columns)
    assert border.det() == 1
    assert all(border[i, i] == 1 for i in range(border.nrows()))
    assert all(border[i, j] == 0
               for i in range(border.nrows()) for j in range(i))

    remaining_rows = [i for i in range(primitive.nrows())
                      if i not in border_rows]
    remaining_columns = [j for j in range(primitive.ncols())
                         if j not in border_columns]
    sign = (permutation_sign(border_rows + remaining_rows)
            * permutation_sign(border_columns + remaining_columns))
    assert sign == (-1) ** s

    report = {
        "s": s,
        "unit_border_size": border.nrows(),
        "unit_border_upper_triangular": True,
        "row_column_permutation_sign": sign,
    }
    if s == 3:
        assert not remaining_rows and not remaining_columns
        return report

    old, old_row_keys, old_column_keys = primitive_data(s - 1)
    # Put the core in the old Ferrers-key order.
    core_rows = [row_keys.index((epsilon, eta, p, x + 1)
                                if eta == 0 else
                                (epsilon, eta, p, x))
                 for epsilon, eta, p, x in old_row_keys]
    core_columns = [column_keys.index((delta, beta, p + 1, x))
                    for delta, beta, p, x in old_column_keys]

    B = submatrix(primitive, border_rows, border_columns)
    C = submatrix(primitive, border_rows, core_columns)
    D = submatrix(primitive, core_rows, border_columns)
    E = submatrix(primitive, core_rows, core_columns)
    schur = fmpq_mat(E) - fmpq_mat(D) * B.inv() * fmpq_mat(C)
    assert all(schur[i, j].q == 1
               for i in range(schur.nrows()) for j in range(schur.ncols()))
    assert schur.det() == old.det()
    report.update({
        "integral_schur_core": True,
        "schur_determinant": int(schur.det()),
        "previous_determinant": int(old.det()),
    })
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[3, 4, 5, 6, 7])
    args = parser.parse_args()
    for value in args.s:
        print(audit(value), flush=True)
