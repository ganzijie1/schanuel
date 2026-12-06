#!/usr/bin/env python3
"""Audit the block-triangular Schur face law of the primitive wedge."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "faces", HERE / "explore-primitive-wedge-face-schur.py")
assert SPEC is not None and SPEC.loader is not None
FACES = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(FACES)


def block(values, row, column):
    return [[values[2 * row + i][2 * column + j] for j in range(2)]
            for i in range(2)]


def assert_face_shape(s: int, face: int):
    _rows, _columns, values = FACES.face_matrix(s, face)
    ell = s - 3 - face
    width = ell + 1
    offset = 2 * width

    # beta=0 is lower triangular in x; beta=1 is upper triangular in x.
    for x in range(width):
        for y in range(x + 1, width):
            assert block(values, x, y) == [[0, 0], [0, 0]]
        for y in range(x):
            shifted = [[values[offset + 2 * x + i][offset + 2 * y + j]
                        for j in range(2)] for i in range(2)]
            assert shifted == [[0, 0], [0, 0]]

    # The beta=1 row block does not see beta=0 columns.
    assert all(values[i][j] == 0
               for i in range(offset, len(values))
               for j in range(offset))

    diagonal = []
    for beta in range(2):
        for x in range(width):
            base = offset if beta else 0
            actual = [[values[base + 2 * x + i][base + 2 * x + j]
                       for j in range(2)] for i in range(2)]
            if face == 1:
                sign = ((-1) ** (ell + x + 1) if beta == 0
                        else (-1) ** (ell + x))
                if beta == 0:
                    normalized_upper = (4 * s * s - 8 * s - 4
                                        + (2 * s if (s + x) % 2 else 0))
                else:
                    normalized_upper = (2 * (s - 3 - x) * (2 * s - x)
                                        - (2 * (s - 1 - x)
                                           if (s + x) % 2 else 0))
                expected = [[sign, sign * normalized_upper], [0, sign]]
            else:
                sign = 1
                if beta == 0:
                    upper = 2 * (2 * s + 1) * (s - 2 * face)
                else:
                    upper = 2 * (s - 2 * face - 1 - x) * (2 * s - x)
                expected = [[1, upper], [0, 1]]
            assert actual == expected, (s, face, beta, x, actual, expected)
            diagonal.append((beta, x, sign, expected[0][1]))
    return diagonal


def audit(s: int):
    assert s >= 4
    faces = []
    for face in range(1, s - 2):
        diagonal = assert_face_shape(s, face)
        faces.append({"P": face, "blocks": len(diagonal)})
    return {"s": s, "faces": faces, "face_triangularity_verified": True}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[4, 5, 6, 7])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
