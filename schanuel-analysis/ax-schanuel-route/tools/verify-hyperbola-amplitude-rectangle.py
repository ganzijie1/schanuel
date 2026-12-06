#!/usr/bin/env python3
"""Verify the exact unitriangular amplitude basis in global U,V coordinates."""

from __future__ import annotations

import argparse
import math

from flint import fmpz_mat


def amplitude_columns(L: int):
    columns = []
    labels = []
    for e in range(-L, L + 1):
        for r in range(L - abs(e) + 1):
            values = {}
            for s in range(r + 1):
                coefficient = math.comb(r, s) * (-1) ** (r - s)
                if e >= 0:
                    exponent = (e + s, s)
                else:
                    exponent = (s, -e + s)
                values[exponent] = coefficient
            columns.append(values)
            labels.append((e, r))
    return labels, columns


def verify(L: int):
    rows = [(i, j) for i in range(L + 1) for j in range(L + 1)]
    row_index = {label: index for index, label in enumerate(rows)}
    labels, columns = amplitude_columns(L)
    assert len(rows) == len(columns) == (L + 1) ** 2
    matrix = fmpz_mat(len(rows), len(columns))
    for column, values in enumerate(columns):
        for exponent, value in values.items():
            matrix[row_index[exponent], column] = value
    determinant = int(matrix.det())
    assert abs(determinant) == 1
    leading = [
        (e + r, r) if e >= 0 else (r, -e + r)
        for e, r in labels
    ]
    assert set(leading) == set(rows)
    return {"L": L, "dimension": len(rows), "determinant": determinant}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=list(range(0, 11)))
    args = parser.parse_args()
    for degree in args.degrees:
        print(verify(degree), flush=True)
