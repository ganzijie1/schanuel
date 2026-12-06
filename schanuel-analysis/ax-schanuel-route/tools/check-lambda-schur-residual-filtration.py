#!/usr/bin/env python3
"""Compute the honest lambda/Schur residual filtration of the central minor.

If A(t)=A_0+t A_1+... is the parity-normalized lambda deformation, the
order-m truncated lifting equations are encoded by the block lower Toeplitz
matrix T_m=(A_{r-s})_{0<=s<=r<m}.  For a nonsingular square polynomial
matrix, null(T_m)-null(T_{m-1}) is the number of local Smith exponents at
t=0 which are at least m.  This includes all Feshbach correction terms and
is therefore safer than repeatedly projecting A_m to ker(A_0),coker(A_0).
"""

from __future__ import annotations

import argparse
import importlib.util
from math import comb
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


VANDERMONDE = load(
    "check-central-minor-vandermonde-obstruction.py", "vandermonde_obstruction"
)


def toeplitz(coefficients, length: int, prime: int):
    """Return T_length for the coefficient matrices A_0,A_1,... ."""
    size = coefficients[0].nrows()
    assert all(A.nrows() == size and A.ncols() == size for A in coefficients)
    matrix = nmod_mat(length * size, length * size, prime)
    for block_row in range(length):
        for block_column in range(block_row + 1):
            gap = block_row - block_column
            if gap >= len(coefficients):
                continue
            block = coefficients[gap]
            row_offset = block_row * size
            column_offset = block_column * size
            for row in range(size):
                for column in range(size):
                    value = block[row, column]
                    if value:
                        matrix[row_offset + row, column_offset + column] = value
    return matrix


def chosen_central_minor(L: int, prime: int):
    basis, labels, stirling = VANDERMONDE.central_matrix(L, prime)
    node = stirling * VANDERMONDE.node_transform(L, prime)
    pivots, rank = VANDERMONDE.pivot_columns(node)
    assert rank == len(labels)
    node_basis = [
        (i, j, u, v)
        for i in range(L + 1)
        for j in range(L + 1)
        for u in range(2 * L + 1)
        for v in range(2 * L + 1)
    ]
    chosen = [node_basis[index] for index in pivots]
    assert len(chosen) == len(labels)
    return labels, chosen


def graded_columns(L: int, count: int):
    """The non-circular candidate from Note 1025."""
    columns = [
        (i, j, u, v)
        for i in range(L + 1)
        for j in range(L + 1)
        for u in range(2 * L + 1)
        for v in range(2 * L + 1)
    ]
    chosen = sorted(columns, key=lambda value: (sum(value),) + value)[:count]
    weight = max(map(sum, chosen))
    assert cumulative_box_count(L, weight - 1) < count <= cumulative_box_count(L, weight)
    return chosen


def cumulative_box_count(L: int, weight: int):
    """Equation (3.2) of Note 1026."""
    B = 2 * L + 1
    total = 0
    for a in range(3):
        for b in range(3):
            top = weight - a * (L + 1) - b * B + 4
            if top >= 4:
                total += (-1) ** (a + b) * comb(2, a) * comb(2, b) * comb(top, 4)
    return total


def audit(L: int, prime: int, max_length: int | None = None, columns=None):
    if columns is None:
        labels, columns = chosen_central_minor(L, prime)
    else:
        _basis, labels, _matrix = VANDERMONDE.central_matrix(L, prime)
    assert len(columns) == len(labels)
    coefficients = [
        VANDERMONDE.lambda_gap_matrix(labels, columns, gap, prime)
        for gap in range(L + 1)
    ]
    size = len(labels)
    evaluation = coefficients[0] + coefficients[1]
    for coefficient in coefficients[2:]:
        evaluation = evaluation + coefficient
    evaluation_rank = evaluation.rank()
    assert evaluation_rank == size
    if max_length is None:
        # The coefficient degree is only L, but corrected Smith chains can
        # be longer (length four at L=2 and five at L=3).
        max_length = 2 * L + 2
    previous_nullity = 0
    residuals = []
    effective_ranks = []
    toeplitz_ranks = []
    for length in range(1, max_length + 1):
        block = toeplitz(coefficients, length, prime)
        rank = block.rank()
        nullity = length * size - rank
        residual = nullity - previous_nullity
        if residuals:
            effective_ranks.append(residuals[-1] - residual)
        else:
            effective_ranks.append(size - residual)
        residuals.append(residual)
        toeplitz_ranks.append(rank)
        previous_nullity = nullity
        if residual == 0:
            break
    assert all(value >= 0 for value in residuals)
    assert all(a >= b for a, b in zip(residuals, residuals[1:]))
    return {
        "L": L,
        "prime": prime,
        "size": size,
        "lambda_one_rank": evaluation_rank,
        "coefficient_ranks": [A.rank() for A in coefficients],
        "toeplitz_ranks": toeplitz_ranks,
        "residual_dimensions": residuals,
        "effective_ranks": effective_ranks,
        "closed": bool(residuals and residuals[-1] == 0),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2])
    parser.add_argument("--primes", nargs="*", type=int, default=[1_000_003, 1_000_033])
    parser.add_argument("--max-length", type=int)
    parser.add_argument("--staircase", choices=("graded", "rref"), default="graded")
    args = parser.parse_args()
    for degree in args.degrees:
        labels, rref_columns = chosen_central_minor(degree, args.primes[0])
        reference_columns = (
            graded_columns(degree, len(labels))
            if args.staircase == "graded"
            else rref_columns
        )
        reports = [
            audit(degree, prime, args.max_length, reference_columns)
            for prime in args.primes
        ]
        signature = [
            (report["residual_dimensions"], report["effective_ranks"], report["closed"])
            for report in reports
        ]
        assert all(item == signature[0] for item in signature[1:]), reports
        for report in reports:
            print(report, flush=True)
