"""Exact and balanced-numerical audit of the compressed boundary kernel K_B."""

import argparse
import gc
from itertools import combinations
from math import factorial

import numpy as np
from flint import fmpq, fmpq_mat

from t2_a3_antimonge_initial import (
    bulk_coefficient,
    finite_coefficient,
    raw_minor,
)


PRIME = 1_000_003


def build_kernel(B, base=2):
    rows, columns, _, _ = raw_minor(B, PRIME)
    size = len(rows)
    endpoints = [index for index, column in enumerate(columns) if column[0]]
    boundary = len(endpoints)
    reference = [[fmpq(0) for _ in range(size)] for _ in range(size)]
    u0 = [[fmpq(0) for _ in range(boundary)] for _ in range(size)]
    u1 = [[fmpq(0) for _ in range(boundary)] for _ in range(size)]
    profiles = ((0, 1, 2, 1), (0, 4, 7, 3))

    for i, (k, color, output_jet) in enumerate(rows):
        for j, (is_endpoint, mode, multiplier, source_jet) in enumerate(columns):
            shift = k - multiplier
            if not 0 <= shift <= 3:
                continue
            coefficient = bulk_coefficient(color, shift, source_jet, output_jet)
            if is_endpoint:
                coefficient = finite_coefficient(
                    color, shift, source_jet, output_jet
                ) - coefficient
            reference[i][j] = fmpq(
                coefficient * mode**shift * base ** (color * mode),
                factorial(shift),
            )

    for local, position in enumerate(endpoints):
        _, mode, multiplier, _ = columns[position]
        for i, (k, color, output_jet) in enumerate(rows):
            shift = k - multiplier
            if output_jet != 3 or not 1 <= shift <= 3:
                continue
            common = fmpq(
                mode**shift * base ** (color * mode), factorial(shift)
            )
            u0[i][local] = profiles[0][shift] * common
            u1[i][local] = profiles[1][shift] * common
            reference[i][position] -= 20 * u0[i][local] - 10 * u1[i][local]

    N = fmpq_mat(reference)
    U = fmpq_mat([u0[row] + u1[row] for row in range(size)])
    transfer = N.solve(U)
    selected = fmpq_mat([
        [transfer[position, column] for column in range(2 * boundary)]
        for position in endpoints
    ])
    compressed_size = B + 1
    kernel = fmpq_mat(compressed_size, compressed_size)
    for i in range(compressed_size):
        for j in range(compressed_size):
            value = selected[i, j]
            for edge in range(2 * boundary):
                weight = 20 if edge < boundary else -10
                value += (
                    selected[i, edge]
                    * weight
                    * selected[edge % boundary, j]
                )
            kernel[i, j] = value
    return kernel


def sign(value):
    return 1 if value > 0 else -1 if value < 0 else 0


def submatrix(matrix, rows, columns):
    return fmpq_mat([
        [matrix[row, column] for column in columns] for row in rows
    ])


def first_sign_regular_failure(matrix):
    n = matrix.nrows()
    for order in range(1, n + 1):
        expected = None
        for rows in combinations(range(n), order):
            for columns in combinations(range(n), order):
                determinant = submatrix(matrix, rows, columns).det()
                current = sign(determinant)
                if not current:
                    return order, rows, columns, 0, expected
                if expected is None:
                    expected = current
                elif current != expected:
                    return order, rows, columns, current, expected
    return None


def checkerboard(matrix):
    n = matrix.nrows()
    return fmpq_mat([
        [((-1) ** (i + j)) * matrix[i, j] for j in range(n)]
        for i in range(n)
    ])


def neville(matrix):
    work = fmpq_mat(matrix)
    n = work.nrows()
    multipliers = []
    for column in range(n - 1):
        for row in range(n - 1, column, -1):
            denominator = work[row - 1, column]
            if not denominator:
                return None, multipliers, (row, column)
            multiplier = work[row, column] / denominator
            multipliers.append(multiplier)
            for target in range(column, n):
                work[row, target] -= multiplier * work[row - 1, target]
    pivots = [work[index, index] for index in range(n)]
    return pivots, multipliers, None


def transpose(matrix):
    return fmpq_mat([
        [matrix[j, i] for j in range(matrix.nrows())]
        for i in range(matrix.ncols())
    ])


def balanced_singular_values(matrix, iterations=30):
    n = matrix.nrows()
    values = np.array([[float(matrix[i, j]) for j in range(n)]
                       for i in range(n)], dtype=float)
    values /= np.max(np.abs(values))
    for _ in range(iterations):
        row_norms = np.linalg.norm(values, axis=1)
        values = (1.0 / np.sqrt(row_norms))[:, None] * values
        column_norms = np.linalg.norm(values, axis=0)
        values = values * (1.0 / np.sqrt(column_norms))[None, :]
    singular = np.linalg.svd(values, compute_uv=False)
    return singular


def audit(B):
    kernel = build_kernel(B)
    n = B + 1
    leading = [
        submatrix(kernel, range(order), range(order)).det()
        for order in range(1, n + 1)
    ]
    leading_signs = [sign(value) for value in leading]
    pivot_ratios = [leading[0]] + [leading[i] / leading[i - 1]
                                   for i in range(1, n)]
    pivots, multipliers, failure = neville(kernel)
    transpose_pivots, transpose_multipliers, transpose_failure = neville(
        transpose(kernel)
    )
    inverse = kernel.inv()
    inverse_checkerboard_signs = {
        sign(((-1) ** (i + j)) * inverse[i, j])
        for i in range(n) for j in range(n)
    }
    singular = balanced_singular_values(kernel)
    result = {
        "B": B,
        "size": n,
        "leading_signs": leading_signs,
        "pivot_ratio_signs": [sign(value) for value in pivot_ratios],
        "neville_pivot_signs": None if pivots is None else [sign(x) for x in pivots],
        "neville_multiplier_signs": sorted({sign(x) for x in multipliers}),
        "neville_failure": failure,
        "transpose_pivot_signs": (
            None if transpose_pivots is None
            else [sign(x) for x in transpose_pivots]
        ),
        "transpose_multiplier_signs": sorted(
            {sign(x) for x in transpose_multipliers}
        ),
        "transpose_failure": transpose_failure,
        "sign_regular_failure": first_sign_regular_failure(kernel),
        "checkerboard_sign_regular_failure": first_sign_regular_failure(
            checkerboard(kernel)
        ),
        "inverse_checkerboard_signs": sorted(inverse_checkerboard_signs),
        "balanced_sigma_max": float(singular[0]),
        "balanced_sigma_min": float(singular[-1]),
        "balanced_condition": float(singular[0] / singular[-1]),
    }
    print(result, flush=True)
    del inverse, kernel
    gc.collect()
    return result


def audit_bordering(max_b):
    previous = build_kernel(2)
    results = []
    for B in range(2, max_b):
        current = build_kernel(B + 1)
        size = B + 1
        overlap = submatrix(current, range(size), range(size))
        difference = fmpq_mat([
            [overlap[i, j] - previous[i, j] for j in range(size)]
            for i in range(size)
        ])
        ratios = fmpq_mat([
            [overlap[i, j] / previous[i, j] for j in range(size)]
            for i in range(size)
        ])
        result = {
            "B_to": B + 1,
            "overlap_size": size,
            "difference_rank": difference.rank(),
            "entrywise_ratio_rank": ratios.rank(),
        }
        print(result, flush=True)
        results.append(result)
        previous = current
        gc.collect()
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-b", type=int, default=5)
    parser.add_argument("--bordering", action="store_true")
    args = parser.parse_args()
    for value in range(2, args.max_b + 1):
        audit(value)
    if args.bordering:
        audit_bordering(args.max_b)
