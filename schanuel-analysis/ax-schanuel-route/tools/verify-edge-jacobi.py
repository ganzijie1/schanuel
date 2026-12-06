#!/usr/bin/env python3
"""Verify the exact coordinate-edge Jacobi eigenbasis and Wronskian."""

from __future__ import annotations

import argparse
import math

from flint import fmpz_mat


def multiply(left, right, maximum):
    result = [0] * (maximum + 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            if i + j <= maximum:
                result[i + j] += a * b
    return result


def edge_polynomial(L: int, r: int):
    first = [math.comb(L - r, degree) for degree in range(L - r + 1)]
    second = [math.comb(r, degree) * 2 ** (r - degree) for degree in range(r + 1)]
    return multiply(first, second, L)


def jacobi_action(coefficients, L: int):
    result = [0] * (L + 1)
    for h, value in enumerate(coefficients):
        if h:
            result[h - 1] -= 2 * h * value
        result[h] += (2 * L - 3 * h) * value
        if h < L:
            result[h + 1] += (L - h) * value
    return result


def verify(L: int):
    columns = [edge_polynomial(L, r) for r in range(L + 1)]
    for r, column in enumerate(columns):
        assert jacobi_action(column, L) == [r * value for value in column]
    matrix = fmpz_mat(L + 1, L + 1)
    for column, values in enumerate(columns):
        for row, value in enumerate(values):
            matrix[row, column] = value
    determinant = int(matrix.det())
    expected = (-1) ** (L * (L + 1) // 2)
    assert determinant == expected
    return {
        "L": L,
        "eigenvalues": list(range(L + 1)),
        "wronskian_determinant": determinant,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=list(range(1, 11)))
    args = parser.parse_args()
    for degree in args.degrees:
        print(verify(degree), flush=True)
