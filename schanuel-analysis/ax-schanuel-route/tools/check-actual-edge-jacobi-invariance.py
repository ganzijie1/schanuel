#!/usr/bin/env python3
"""Test the canonical observed edge against the transported edge Jacobi operator.

The actual preterminal kernel is restricted to the square side i=L.  Via
the unitriangular amplitude change of note 150, the square-side coordinate
with amplitude label j=r is the top term of the triangular edge vector
B_r.  Since J_L B_r=r B_r, the transported edge operator is diagonal in j.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

from flint import fmpq, fmpq_mat, nmod_mat


HERE = Path(__file__).resolve().parent


def load_module(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load_module("analyze-logproduct-stirling-hilbert.py", "actual_rows")
BOUNDARY = load_module("analyze-terminal-boundary-basis.py", "boundary_basis")


def concatenate(left: nmod_mat, right: nmod_mat, prime: int) -> nmod_mat:
    assert left.nrows() == right.nrows()
    result = nmod_mat(left.nrows(), left.ncols() + right.ncols(), prime)
    for row in range(result.nrows()):
        for column in range(left.ncols()):
            result[row, column] = left[row, column]
        for column in range(right.ncols()):
            result[row, left.ncols() + column] = right[row, column]
    return result


def analyze(degree: int, cutoff: int, prime: int = 1_000_003):
    basis, labels, rows = ANALYZER.labeled_rows(degree, cutoff + 1, prime)
    old = BOUNDARY.sparse_matrix(
        [row for label, row in zip(labels, rows) if label[0] < cutoff],
        len(basis),
        prime,
    )
    kernel = BOUNDARY.actual_kernel(old, prime)

    edge_indices = [
        index for index, (i, _j, _c, _d) in enumerate(basis) if i == degree
    ]
    edge = BOUNDARY.submatrix_rows(kernel, edge_indices, prime)
    jacobi_edge = nmod_mat(edge.nrows(), edge.ncols(), prime)
    for target_row, source_index in enumerate(edge_indices):
        _i, j, _c, _d = basis[source_index]
        for column in range(edge.ncols()):
            jacobi_edge[target_row, column] = j * edge[target_row, column]

    enlarged = concatenate(edge, jacobi_edge, prime)
    return kernel.ncols(), edge.rank(), enlarged.rank()


def stirling_second(size: int):
    values = [[0] * size for _ in range(size)]
    values[0][0] = 1
    for n in range(1, size):
        for k in range(1, n + 1):
            values[n][k] = values[n - 1][k - 1] + k * values[n - 1][k]
    return values


def exact_matrix(degree: int, cutoff: int):
    """Rebuild labeled_rows over Q instead of reducing factorials mod p."""
    basis = ANALYZER._CENTERED.centered_basis(degree)
    stirling = stirling_second(cutoff)
    rows = {}
    for column, (i, j, first_order, second_order) in enumerate(basis):
        additive_degree = i + j
        for order in range(cutoff):
            for first_power in range(first_order, order + 1):
                first_value = Fraction(
                    factorial(first_order) * stirling[first_power][first_order],
                    factorial(first_power),
                )
                for second_power in range(
                    second_order, order - first_power + 1
                ):
                    polynomial_power = order - first_power - second_power
                    if polynomial_power > additive_degree:
                        continue
                    second_value = Fraction(
                        factorial(second_order)
                        * stirling[second_power][second_order],
                        factorial(second_power),
                    )
                    exponent = i - j + first_power - second_power
                    value = (
                        comb(additive_degree, polynomial_power)
                        * first_value
                        * second_value
                    )
                    if value:
                        row = rows.setdefault((order, exponent), {})
                        row[column] = row.get(column, Fraction()) + value
    labels = sorted(rows)
    matrix = fmpq_mat(len(labels), len(basis))
    for row_index, label in enumerate(labels):
        for column, value in rows[label].items():
            matrix[row_index, column] = fmpq(value.numerator, value.denominator)
    return basis, matrix


def rational_nullspace(matrix: fmpq_mat):
    reduced, rank = matrix.rref()
    pivots = []
    next_row = 0
    for column in range(matrix.ncols()):
        if next_row < rank and reduced[next_row, column] != 0:
            pivots.append(column)
            next_row += 1
    pivot_set = set(pivots)
    free = [column for column in range(matrix.ncols()) if column not in pivot_set]
    kernel = fmpq_mat(matrix.ncols(), len(free))
    for target, free_column in enumerate(free):
        kernel[free_column, target] = 1
        for row, pivot in enumerate(pivots):
            kernel[pivot, target] = -reduced[row, free_column]
    return kernel


def analyze_exact(degree: int, cutoff: int):
    basis, old = exact_matrix(degree, cutoff)
    kernel = rational_nullspace(old)
    edge_indices = [
        index for index, (i, _j, _c, _d) in enumerate(basis) if i == degree
    ]
    edge = fmpq_mat(len(edge_indices), kernel.ncols())
    jacobi_edge = fmpq_mat(len(edge_indices), kernel.ncols())
    for target_row, source_index in enumerate(edge_indices):
        _i, j, _c, _d = basis[source_index]
        for column in range(kernel.ncols()):
            edge[target_row, column] = kernel[source_index, column]
            jacobi_edge[target_row, column] = j * kernel[source_index, column]
    enlarged = fmpq_mat(edge.nrows(), 2 * edge.ncols())
    for row in range(edge.nrows()):
        for column in range(edge.ncols()):
            enlarged[row, column] = edge[row, column]
            enlarged[row, edge.ncols() + column] = jacobi_edge[row, column]
    return kernel.ncols(), edge.rank(), enlarged.rank()


if __name__ == "__main__":
    cases = [(1, 5), (2, 14), (3, 27)]
    print("L Q kernel edge_rank enlarged_rank leakage")
    for degree, cutoff in cases:
        nullity, edge_rank, enlarged_rank = analyze_exact(degree, cutoff)
        leakage = enlarged_rank - edge_rank
        print(degree, cutoff, nullity, edge_rank, enlarged_rank, leakage)
        assert edge_rank == nullity
        assert leakage > 0
    print("PASS over Q: the canonical observed-edge image is not J_L-invariant")
