#!/usr/bin/env python3
"""Audit the raw triangular law on every stable primitive-wedge face."""

from __future__ import annotations

import argparse
import importlib.util
from math import comb
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ladder", HERE / "check-primitive-wedge-unit-pivot-ladder.py")
assert SPEC is not None and SPEC.loader is not None
LADDER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(LADDER)


def two_by_two(values, offset, x):
    return [[values[offset + 2 * x + i][offset + 2 * x + j]
             for j in range(2)] for i in range(2)]


def audit(s):
    matrix, rows, columns = LADDER.primitive_data(s)
    row_pos = {key: i for i, key in enumerate(rows)}
    column_pos = {key: j for j, key in enumerate(columns)}
    m = s - 3
    faces = 0
    blocks = 0
    for P in range(2, s - 2):
        ell = m - P
        face_columns = sorted((key for key in columns if key[2] == P),
                              key=lambda key: (key[1], key[3], key[0]))
        face_rows = [LADDER.expected_pivot(m, key)[0]
                     for key in face_columns]
        values = [[int(matrix[row_pos[row], column_pos[column]])
                   for column in face_columns] for row in face_rows]
        width = ell + 1
        offset = 2 * width

        # The raw face already has both opposite triangularities.
        for x in range(width):
            for y in range(x + 1, width):
                assert all(values[2 * x + i][2 * y + j] == 0
                           for i in range(2) for j in range(2))
            for y in range(x):
                assert all(values[offset + 2 * x + i][offset + 2 * y + j] == 0
                           for i in range(2) for j in range(2))
        assert all(values[i][j] == 0
                   for i in range(offset, len(values))
                   for j in range(offset))

        for x in range(width):
            b0 = comb(2 * s + 1 + P, P)
            q0 = 2 * (2 * s + 1) * (s - P)
            assert two_by_two(values, 0, x) == [[b0, b0 * q0], [0, b0]]

            b1 = comb(2 * s + P - x, P)
            q1 = 2 * (2 * s - x) * (s - P - x - 1)
            assert two_by_two(values, offset, x) == [[b1, b1 * q1], [0, b1]]
            blocks += 2
        faces += 1
    return {"s": s, "stable_faces": faces, "raw_diagonal_blocks": blocks}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[5, 6, 7, 8])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
