#!/usr/bin/env python3
"""Compute the coupled lambda-Smith filtration by a small Schur complement.

This is algebraically equivalent to the block-Toeplitz nullity calculation
in check-lambda-schur-residual-filtration.py.  It performs the large A_0
elimination once, eliminates its invertible block as a formal series, and
subsequently works on the (much smaller) Schur complement.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SLOW = load("check-lambda-schur-residual-filtration.py", "lambda_smith_slow")
VANDERMONDE = SLOW.VANDERMONDE


def first_columns(matrix: nmod_mat, count: int) -> nmod_mat:
    out = nmod_mat(matrix.nrows(), count, matrix.modulus())
    for row in range(matrix.nrows()):
        for column in range(count):
            value = matrix[row, column]
            if value:
                out[row, column] = value
    return out


def submatrix(matrix: nmod_mat, rows: list[int], columns: list[int]) -> nmod_mat:
    out = nmod_mat(len(rows), len(columns), matrix.modulus())
    for i, row in enumerate(rows):
        for j, column in enumerate(columns):
            value = matrix[row, column]
            if value:
                out[i, j] = value
    return out


def pivot_columns(matrix: nmod_mat) -> list[int]:
    reduced, rank = matrix.rref()
    pivots: list[int] = []
    previous = -1
    for row in range(rank):
        pivot = next(
            column
            for column in range(previous + 1, matrix.ncols())
            if reduced[row, column]
        )
        pivots.append(pivot)
        previous = pivot
    return pivots


def audit(L: int, prime: int, max_length: int = 16):
    _basis, labels, _matrix = VANDERMONDE.central_matrix(L, prime)
    columns = SLOW.graded_columns(L, len(labels))
    coefficients = [
        VANDERMONDE.lambda_gap_matrix(labels, columns, gap, prime)
        for gap in range(L + 1)
    ]
    A0 = coefficients[0]
    size = A0.nrows()

    defect = size - A0.rank()
    # Select one invertible rank(A0)-minor and use it as the B block in a
    # 2-by-2 decomposition.  Its complementary Schur block has size defect.
    pivot_cols = pivot_columns(A0)
    pivot_rows = pivot_columns(A0.transpose())
    assert len(pivot_cols) == len(pivot_rows) == size - defect
    pivot_row_set, pivot_col_set = set(pivot_rows), set(pivot_cols)
    other_rows = [row for row in range(size) if row not in pivot_row_set]
    other_cols = [column for column in range(size) if column not in pivot_col_set]
    B = [submatrix(A, pivot_rows, pivot_cols) for A in coefficients]
    E = [submatrix(A, pivot_rows, other_cols) for A in coefficients]
    C = [submatrix(A, other_rows, pivot_cols) for A in coefficients]
    D = [submatrix(A, other_rows, other_cols) for A in coefficients]
    B0_inverse = B[0].inv()

    # X=B(t)^(-1)E(t), obtained without forming the inverse series.  After
    # the one B0 inversion, only rank(A0)-by-defect products remain.
    X: list[nmod_mat] = []
    schur: list[nmod_mat] = []
    for order in range(max_length):
        rhs = E[order] if order <= L else nmod_mat(len(pivot_rows), defect, prime)
        for gap in range(1, min(L, order) + 1):
            rhs -= B[gap] * X[order - gap]
        X.append(B0_inverse * rhs)
        value = D[order] if order <= L else nmod_mat(defect, defect, prime)
        for gap in range(0, min(L, order) + 1):
            value -= C[gap] * X[order - gap]
        schur.append(value)
    assert schur[0].rank() == 0

    # S(t)=tR(t). Positive Smith exponents of A are one plus those of R.
    # Toeplitz ranks are now taken only on defect-by-defect blocks.
    reduced = schur[1:]
    residuals = [defect]
    previous_nullity = 0
    for length in range(1, len(reduced) + 1):
        block = SLOW.toeplitz(reduced, length, prime)
        nullity = length * defect - block.rank()
        survivor_count = nullity - previous_nullity
        residuals.append(survivor_count)
        previous_nullity = nullity
        print({"L": L, "prime": prime, "level": length + 1,
               "residual": survivor_count}, flush=True)
        if survivor_count == 0:
            break
    effective_ranks = [size - defect] + [
        residuals[index - 1] - residuals[index]
        for index in range(1, len(residuals))
    ]

    multiplicities = {
        level: residuals[level - 1] - residuals[level]
        for level in range(1, len(residuals))
        if residuals[level - 1] != residuals[level]
    }
    if residuals[-1] == 0:
        determinant_order = sum(residuals)
    else:
        determinant_order = None
    return {
        "L": L,
        "prime": prime,
        "size": size,
        "coefficient_ranks": [matrix.rank() for matrix in coefficients],
        "residual_dimensions": residuals,
        "effective_ranks": effective_ranks,
        "smith_multiplicities": multiplicities,
        "closed": residuals[-1] == 0,
        "determinant_order": determinant_order,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[2, 3])
    parser.add_argument("--primes", nargs="*", type=int,
                        default=[1_000_003, 1_000_033])
    parser.add_argument("--max-length", type=int, default=16)
    args = parser.parse_args()
    for degree in args.degrees:
        reports = [audit(degree, prime, args.max_length) for prime in args.primes]
        signatures = [
            (report["residual_dimensions"], report["smith_multiplicities"],
             report["closed"], report["determinant_order"])
            for report in reports
        ]
        assert all(signature == signatures[0] for signature in signatures[1:])
        for report in reports:
            print(report, flush=True)
