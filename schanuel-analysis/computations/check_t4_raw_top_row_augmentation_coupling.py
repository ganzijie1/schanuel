#!/usr/bin/env python3
"""Low-memory exact audit of raw-to-top-row augmentation and its repair."""

from __future__ import annotations

from itertools import product
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from t4_production_conormal_window_embedding import (
    production_matrix,
    source_labels,
    target_labels,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-RAW-TOP-ROW-AUGMENTATION-COUPLING-AUDIT.md"


def smith_factors(matrix: sp.MatrixBase) -> list[int]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    ]


def primitive_columns(matrix: sp.MatrixBase) -> list[sp.Matrix]:
    columns = []
    for vector in sp.Matrix(matrix).nullspace():
        denominator = sp.ilcm(*[sp.denom(value) for value in vector])
        integral = (denominator * vector).applyfunc(int)
        content = sp.igcd(*[abs(int(value)) for value in integral if value])
        columns.append(integral.applyfunc(lambda value: int(value) // content))
    return columns


def saturated_kernel_basis(phi: sp.Matrix) -> sp.Matrix:
    columns = primitive_columns(phi)
    kernel = sp.Matrix.hstack(*columns)
    for coefficients in product((0, 1), repeat=kernel.cols):
        if not any(coefficients):
            continue
        combined = kernel * sp.Matrix(coefficients)
        if all(int(value) % 2 == 0 for value in combined):
            columns[coefficients.index(1)] = combined / 2
            break
    saturated = sp.Matrix.hstack(*columns)
    assert smith_factors(saturated) == [1] * saturated.cols
    assert phi * saturated == sp.zeros(phi.rows, saturated.cols)
    return saturated


def rank_mod_two(matrix: sp.MatrixBase) -> int:
    rows = [[int(value) % 2 for value in matrix.row(i)] for i in range(matrix.rows)]
    rank = 0
    for column in range(matrix.cols):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i][column]:
                rows[i] = [x ^ y for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def spencer_source(labels: list[tuple[int, int, int]]) -> sp.Matrix:
    index = {label: i for i, label in enumerate(labels)}
    lowering = sp.zeros(len(labels))
    for column, (s, mode, order) in enumerate(labels):
        if s and order:
            lowering[index[(s - 1, mode, order - 1)], column] = -s * order
    return lowering


def check_persistence_length_one() -> None:
    # The six local collar columns have this universal block on the two old
    # top rows and the four ordinary-jet-one tail rows.
    s = 3
    collar = [(s, mode, order) for mode in range(2) for order in range(3)]
    local_rows = (
        [(s, colour, 0) for colour in range(2)]
        + [(s, colour, 1) for colour in range(2)]
        + [(s + 1, colour, 1) for colour in range(2)]
    )
    local = production_matrix(local_rows, collar)
    assert local.det() == -2
    right_inverse_on_top = sp.Matrix(
        [
            [1, 0],
            [2, -2],
            [-3, 3],
            [0, 0],
            [-2, 2],
            [2, -2],
        ]
    )
    assert local * right_inverse_on_top == sp.Matrix.vstack(
        sp.eye(2), sp.zeros(4, 2)
    )

    # Therefore each old top class becomes an integral boundary using only
    # the newly admitted s=q+1 source collar, for every q.
    for q in range(8):
        rows = target_labels(q + 1, ordinary_order=1, colours=1)
        columns = source_labels(q + 1, modes=2, orders=3)
        phi = production_matrix(rows, columns)
        collar_indices = [columns.index((q + 1, mode, order)) for mode in range(2) for order in range(3)]
        for colour in range(2):
            vector = sp.zeros(phi.cols, 1)
            for local_column, global_column in enumerate(collar_indices):
                vector[global_column, 0] = right_inverse_on_top[local_column, colour]
            expected = sp.zeros(phi.rows, 1)
            expected[rows.index((q + 1, colour, 0)), 0] = 1
            assert phi * vector == expected


def fixed_q2_coupled_boundary() -> tuple[sp.Matrix, sp.Matrix, sp.Matrix, sp.Matrix]:
    rows = target_labels(2, ordinary_order=1, colours=1)
    labels = source_labels(2, modes=2, orders=3)
    phi = production_matrix(rows, labels)
    kernel = saturated_kernel_basis(phi)
    lowering = spencer_source(labels)

    assert phi.shape == (16, 18)
    assert smith_factors(phi) == [1] * 13 + [2]
    assert rank_mod_two(phi) == 13
    assert kernel.shape == (18, 4)

    escape = phi * lowering * kernel
    assert escape.rank() == 4
    assert smith_factors(escape) == [1, 2, 2, 2]

    # Five minimal non-product target rows.  The first four split the
    # saturated kernel; the fifth removes the residual mod-two defect.
    coupling = sp.zeros(5, 18)
    coupling[0, 8] = 1
    coupling[1, 11] = 1
    coupling[2, 2] = -1
    coupling[2, 11] = 1
    coupling[3, 0] = coupling[3, 2] = coupling[3, 5] = 1
    coupling[4, :] = sp.Matrix(
        [[0, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]]
    )
    assert coupling[:4, :] * kernel == sp.eye(4)
    assert rank_mod_two(phi.col_join(coupling[:4, :])) == 17
    assert rank_mod_two(phi.col_join(coupling)) == 18

    graph = phi.col_join(coupling)
    assert smith_factors(graph) == [1] * 18

    # One unit source collar kills the third free complement while avoiding
    # the two top ordinary-order-zero rows 12 and 14.
    unit_collar = sp.zeros(21, 1)
    unit_collar[15, 0] = 1
    boundary = graph.row_join(unit_collar)
    assert smith_factors(boundary) == [1] * 19
    assert boundary.rank() == 19
    assert boundary[12, :] == sp.zeros(1, 19)
    assert boundary[14, :] == sp.zeros(1, 19)

    return boundary, lowering, phi, kernel


def check_strict_coupled_augmentation() -> None:
    boundary, lowering, _, _ = fixed_q2_coupled_boundary()

    # Deleting the two literal top rows gives a unimodular square minor.
    kept_rows = [row for row in range(21) if row not in (12, 14)]
    square = boundary.extract(kept_rows, range(19))
    assert square.det() == -1
    row_projection = sp.zeros(19, 21)
    for i, row in enumerate(kept_rows):
        row_projection[i, row] = 1
    left_inverse = square.inv() * row_projection
    assert all(value.q == 1 for value in left_inverse)
    assert left_inverse * boundary == sp.eye(19)

    # Extend the actual source Spencer lowering by zero on the unit collar.
    source_connection = sp.diag(lowering, sp.zeros(1, 1))
    target_connection = boundary * source_connection * left_inverse
    assert target_connection * boundary == boundary * source_connection

    top = sp.zeros(21, 2)
    top[12, 0] = 1
    top[14, 1] = 1
    assert left_inverse * top == sp.zeros(19, 2)
    assert target_connection * top == sp.zeros(21, 2)

    # The quotient retraction is literally the two top coordinates.
    quotient = sp.zeros(2, 21)
    quotient[0, 12] = 1
    quotient[1, 14] = 1
    assert quotient * boundary == sp.zeros(2, 19)
    assert quotient * top == sp.eye(2)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "PRODUCT_SPENCER_CHAIN_EQUATION: IMPOSSIBLE",
        "Q2_SPENCER_KERNEL_ESCAPE_RANK: 4",
        "MINIMAL_PRIMITIVE_TARGET_COUPLING_ROWS: 5",
        "MINIMAL_UNIT_SOURCE_COLLAR_ROWS: 1",
        "FIXED_MAX_Q2_STRICT_COUPLED_CHAIN_MAP: PROVED",
        "FIXED_MAX_Q2_TOP_THETA_AUGMENTATION: PROVED_ON_NEW_ENDPOINT",
        "OLD_TOP_CLASS_PERSISTENCE_LENGTH: 1",
        "CROSS_Q_TOP_CLASS_ACCUMULATION: IMPOSSIBLE",
        "ACTUAL_T4_LABEL_MAP: NOT_CONSTRUCTED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_persistence_length_one()
    check_strict_coupled_augmentation()
    check_report_contract()
    print("old top-row collar right inverse: integral and universal")
    print("old top-row persistence length: 1")
    print("q=2 naked Spencer escape rank: 4")
    print("minimal primitive coupling: 5 target rows plus 1 unit source collar")
    print("fixed-q coupled top augmentation: strict and horizontal")
    print("actual T4 label map: not constructed")
    print("T4_RAW_TOP_ROW_AUGMENTATION_COUPLING: PASS")


if __name__ == "__main__":
    main()
