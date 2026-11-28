#!/usr/bin/env python3
"""Exact finite-rank Kummer/CommonRoy factorization audit."""

from __future__ import annotations

from itertools import product
from math import gcd
from pathlib import Path

import sympy as sp

from check_commonroy_q2_typed_mixed_corner_closure import build_corner
from check_commonroy_q2_quotient_stabilization import flint_matrix, smith_factors


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "KUMMER-COMMONROY-ADAPTIVE-RANK-FACTORIZATION.md"


def mod2(matrix):
    return [[int(matrix[i, j]) & 1 for j in range(matrix.cols)]
            for i in range(matrix.rows)]


def f2_rref(matrix):
    if not matrix:
        return [], []
    work = [row[:] for row in matrix]
    rows, columns = len(work), len(work[0])
    pivots = []
    pivot_row = 0
    for column in range(columns):
        pivot = next((row for row in range(pivot_row, rows)
                      if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        for row in range(rows):
            if row != pivot_row and work[row][column]:
                work[row] = [left ^ right
                             for left, right in zip(work[row], work[pivot_row])]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == rows:
            break
    return work, pivots


def f2_rank(matrix):
    if not matrix:
        return 0
    return len(f2_rref(matrix)[1])


def f2_nullspace(matrix, columns=None):
    if not matrix:
        assert columns is not None
        return [[1 if row == column else 0 for row in range(columns)]
                for column in range(columns)]
    reduced, pivots = f2_rref(matrix)
    column_count = len(matrix[0])
    free = [column for column in range(column_count) if column not in pivots]
    basis = []
    for free_column in free:
        vector = [0] * column_count
        vector[free_column] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = reduced[row][free_column]
        basis.append(vector)
    return basis


def f2_matmul(left, right):
    if not left:
        return []
    inner = len(left[0])
    assert inner == len(right)
    columns = len(right[0]) if right else 0
    return [[sum(left[i][k] * right[k][j] for k in range(inner)) & 1
             for j in range(columns)] for i in range(len(left))]


def columns_to_matrix(columns, rows=10):
    if not columns:
        return [[] for _ in range(rows)]
    return [[columns[column][row] for column in range(len(columns))]
            for row in range(rows)]


def adapted_binary_basis(kappa):
    """Columns: a section of kappa, followed by a basis of ker(kappa)."""
    rank = f2_rank(kappa)
    if rank == 0:
        section = []
        kernel = f2_nullspace([], columns=10)
    else:
        _, pivot_columns = f2_rref(kappa)
        section = [[kappa[row][column] for row in range(rank)]
                   for column in pivot_columns]
        # The section vectors live in the domain, not the target.
        section = [[1 if row == column else 0 for row in range(10)]
                   for column in pivot_columns]
        kernel = f2_nullspace(kappa)
    basis = columns_to_matrix(section + kernel)
    assert f2_rank(basis) == 10
    transformed = f2_matmul(kappa, basis) if rank else []
    if rank:
        assert f2_rank([row[:rank] for row in transformed]) == rank
        assert all(value == 0 for row in transformed for value in row[rank:])
    return basis


def unimodular_lift(binary_matrix):
    """Lift GL_n(F_2) to GL_n(Z) using elementary row operations."""
    size = len(binary_matrix)
    work = [row[:] for row in binary_matrix]
    lift_left = sp.eye(size)
    for column in range(size):
        pivot = next(row for row in range(column, size) if work[row][column])
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            lift_left.row_swap(column, pivot)
        for row in range(size):
            if row != column and work[row][column]:
                work[row] = [left ^ right
                             for left, right in zip(work[row], work[column])]
                lift_left[row, :] = lift_left[row, :] + lift_left[column, :]
    assert work == [[1 if row == column else 0 for column in range(size)]
                    for row in range(size)]
    lift = lift_left.inv()
    assert all(value.q == 1 for value in lift)
    assert abs(int(lift.det())) == 1
    assert mod2(lift) == binary_matrix
    return lift


def f2_strict_metric_condition(kappa, metric_mod2):
    """Whether ker(kappa) has an orthogonal section carrying all labels."""
    rank = f2_rank(kappa)
    if rank == 0:
        return True
    kernel_columns = f2_nullspace(kappa)
    kernel = columns_to_matrix(kernel_columns)
    # K^T M consists of one row for each kernel basis vector.
    equations = []
    for vector in kernel_columns:
        equations.append([
            sum(vector[i] * metric_mod2[i][j] for i in range(10)) & 1
            for j in range(10)
        ])
    orthogonal_columns = f2_nullspace(equations, columns=10)
    orthogonal = columns_to_matrix(orthogonal_columns)
    restriction = f2_matmul(kappa, orthogonal)
    return f2_rank(restriction) == rank


def denominator_lcm(matrix):
    result = 1
    for value in matrix:
        result = int(sp.ilcm(result, int(sp.denom(value))))
    return result


def build_actual_metric():
    maps, _, _, _, corners, _, _ = build_corner()
    f0 = maps[0].col_join(corners[0])
    retained = [row for row in range(f0.rows) if row not in (16, 17, 18)]
    correction = f0[retained, :]
    hnf_raw, transform_raw = flint_matrix(correction).hnf(transform=True)
    hnf = sp.Matrix(hnf_raw.nrows(), hnf_raw.ncols(),
                    lambda i, j: int(hnf_raw[i, j]))
    transform = sp.Matrix(transform_raw.nrows(), transform_raw.ncols(),
                          lambda i, j: int(transform_raw[i, j]))
    nonzero = [row for row in range(hnf.rows)
               if any(hnf[row, column] for column in range(hnf.cols))]
    row_basis = hnf[nonzero, :]
    coefficient = transform.inv()[:, nonzero]
    metric = coefficient.T * coefficient
    return row_basis, metric


def character_projection_denominator(rank, group_order=32768):
    if rank == 0:
        return 1
    values = [sum(signs) for signs in product((-1, 1), repeat=rank)]
    content = 0
    for value in values:
        content = gcd(content, abs(value))
    return group_order // content


def main():
    row_basis, metric = build_actual_metric()
    assert row_basis.shape == (10, 12)
    assert smith_factors(row_basis) == (1,) * 10
    assert metric.det() == 1900
    assert smith_factors(metric) == (1,) * 8 + (10, 190)
    metric_mod2 = mod2(metric)
    assert f2_rank(metric_mod2) == 8
    assert len(f2_nullspace(metric_mod2)) == 2

    # Every rank admits an adapted coefficient basis and a unimodular lift.
    adapted_costs = {}
    for rank in range(11):
        kappa = [] if rank == 0 else [
            [1 if column == row else ((column + 2 * row) % 3 == 0)
             for column in range(10)]
            for row in range(rank)
        ]
        # Force a visibly full-rank left block.
        for row in range(rank):
            for column in range(rank):
                kappa[row][column] = 1 if row == column else 0
        assert f2_rank(kappa) == rank
        binary_basis = adapted_binary_basis(kappa)
        lift = unimodular_lift(binary_basis)
        assert smith_factors(lift) == (1,) * 10
        transformed_metric = lift.T * metric * lift
        assert smith_factors(transformed_metric) == (1,) * 8 + (10, 190)
        adapted_costs[rank] = {
            "basis_determinant": abs(int(lift.det())),
            "smith_index_cost": 1,
        }

    # Same rank, different strict metric answer: rank alone is insufficient.
    good_rank_one = [[1] + [0] * 9]
    bad_rank_one = [[0, 1, 1] + [0] * 7]
    assert f2_rank(good_rank_one) == f2_rank(bad_rank_one) == 1
    assert f2_strict_metric_condition(good_rank_one, metric_mod2)
    assert not f2_strict_metric_condition(bad_rank_one, metric_mod2)

    # The bad map also has two nonzero dependent eigenline labels.  A stable
    # subspace of ten distinct character lines is a sum of a subset of lines,
    # so it cannot turn their relation into a label-zero eigenline.
    def eigenline_split_possible(kappa):
        rank = f2_rank(kappa)
        columns = [[kappa[row][column] for row in range(rank)]
                   for column in range(10)]
        nonzero = [column for column in columns if any(column)]
        return len(nonzero) == rank and f2_rank(columns_to_matrix(nonzero, rank)) == rank

    assert eigenline_split_possible(good_rank_one)
    assert not eigenline_split_possible(bad_rank_one)

    # A product-character basis repairs the F_2 labels but leaves the fixed
    # Q-span whenever a new exponent has Hamming weight at least two.
    product_character = [1, 1] + [0] * 8
    original_characters = [
        [1 if row == column else 0 for row in range(10)]
        for column in range(10)
    ]
    assert product_character not in original_characters

    # Character-line projection costs depend only on parity of the selected
    # number of independent characters, not on the Kummer rank decomposition.
    projection_costs = {
        rank: character_projection_denominator(rank) for rank in range(11)
    }
    assert projection_costs[0] == 1
    assert all(projection_costs[rank] == (32768 if rank % 2 else 16384)
               for rank in range(1, 11))

    # Orthogonalizing a chosen integral coefficient section has basis-dependent
    # cost.  Two rank-one coordinate sections already give denominators 2 and 3.
    orthogonal_costs = {}
    for coordinate in (0, 1):
        sensitive = sp.eye(10)[:, [coordinate]]
        complement_indices = [index for index in range(10) if index != coordinate]
        complement = sp.eye(10)[:, complement_indices]
        gram_sensitive = sensitive.T * metric * sensitive
        cross = sensitive.T * metric * complement
        shear = gram_sensitive.inv() * cross
        denominator = denominator_lcm(shear)
        cleared_complement = denominator * (complement - sensitive * shear)
        assert sensitive.T * metric * cleared_complement == sp.zeros(1, 9)
        full_cleared = sensitive.row_join(cleared_complement)
        assert abs(int(full_cleared.det())) == denominator**9
        orthogonal_costs[coordinate] = {
            "gram": int(gram_sensitive[0, 0]),
            "clearing_denominator": denominator,
            "uniform_cleared_index": denominator**9,
        }
    assert orthogonal_costs[0]["clearing_denominator"] == 2
    assert orthogonal_costs[1]["clearing_denominator"] == 3

    body = REPORT.read_text(encoding="utf-8")
    for token in (
        "ARBITRARY-RANK COEFFICIENT BASIS SPLIT             ALWAYS, SMITH COST 1",
        "FIXED WALSH-EIGENLINE ADAPTATION                   CONDITIONAL",
        "STRICT METRIC-ORTHOGONAL ADAPTATION                CONDITIONAL",
        "RANK-ONLY UNIVERSAL ADAPTIVE WINDOW                NO-GO",
        "THETA GAIN / SCHANUEL                              NOT CLAIMED",
    ):
        assert token in body, token

    print({
        "actual_metric_smith": smith_factors(metric),
        "actual_metric_determinant": metric.det(),
        "metric_mod2_rank": f2_rank(metric_mod2),
        "metric_mod2_radical_dimension": len(f2_nullspace(metric_mod2)),
        "all_ranks_unimodularly_adapted": adapted_costs,
        "same_rank_strict_metric_good": good_rank_one,
        "same_rank_strict_metric_bad": bad_rank_one,
        "fixed_eigenline_bad_example": bad_rank_one,
        "rank_adaptive_character_projection_denominators": projection_costs,
        "rank_one_orthogonalization_costs": orthogonal_costs,
        "theta_gain_or_schanuel": False,
    })


if __name__ == "__main__":
    main()
