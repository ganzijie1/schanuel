#!/usr/bin/env python3
"""Print face Schur complements in the closed primitive-wedge ladder."""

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


def eliminate_before_face(s: int, face: int):
    matrix, rows, columns = LADDER.primitive_data(s)
    m = s - 3
    ordered = sorted(columns, key=lambda key: (key[2], key[1], key[3], key[0]))
    for column in [key for key in ordered if key[2] < face]:
        row, sign = LADDER.expected_pivot(m, column)
        i, j = rows.index(row), columns.index(column)
        assert int(matrix[i, j]) == sign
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
    return matrix, rows, columns


def face_matrix(s: int, face: int):
    matrix, rows, columns = eliminate_before_face(s, face)
    m = s - 3
    face_columns = sorted((key for key in columns if key[2] == face),
                          key=lambda key: (key[1], key[3], key[0]))
    face_rows = [LADDER.expected_pivot(m, key)[0] for key in face_columns]
    row_pos = {key: i for i, key in enumerate(rows)}
    col_pos = {key: j for j, key in enumerate(columns)}
    return face_rows, face_columns, [[int(matrix[row_pos[r], col_pos[c]])
                                      for c in face_columns]
                                     for r in face_rows]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("s", type=int)
    parser.add_argument("face", type=int)
    args = parser.parse_args()
    rows, columns, values = face_matrix(args.s, args.face)
    print("columns", columns)
    print("rows", rows)
    for row, values_row in zip(rows, values):
        print(row, values_row)


if __name__ == "__main__":
    main()
