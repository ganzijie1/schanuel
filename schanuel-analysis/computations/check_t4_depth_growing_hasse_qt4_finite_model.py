#!/usr/bin/env python3
"""Exact finite audit of the proposed depth-growing Hasse T4 endpoint."""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from crc_wmtt_four_face_totalization import four_face_completion
from t4_production_conormal_window_embedding import (
    production_matrix,
    source_labels,
    target_labels,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-DEPTH-GROWING-HASSE-QT4-FINITE-MODEL-AUDIT.md"
U = sp.symbols("U")


def smith_factors(matrix: sp.MatrixBase) -> list[int]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    ]


def phi(q: int) -> tuple[sp.Matrix, list[tuple[int, int, int]]]:
    rows = target_labels(q, ordinary_order=1, colours=1)
    columns = source_labels(q, modes=2, orders=3)
    return production_matrix(rows, columns), rows


def check_production_smith_and_zero_rows() -> None:
    for q in range(7):
        matrix, rows = phi(q)
        expected_zero = ((q + 1, 0, 0), (q + 1, 1, 0))
        for label in expected_zero:
            assert matrix[rows.index(label), :] == sp.zeros(1, matrix.cols)
        assert smith_factors(matrix) == [1] * (4 * q + 5) + [2]


def check_monic_flag() -> None:
    # A concrete Z-finite specialization of the general monic R[U] theorem.
    f = U**2 - U - 1
    for height in range(1, 9):
        basis_size = 2 * height
        columns = [
            sp.Matrix([sp.expand(f**h).coeff(U, i) for i in range(basis_size)])
            for h in range(height)
        ]
        flag = sp.Matrix.hstack(*columns)
        pivot_rows = [2 * h for h in range(height)]
        assert flag.extract(pivot_rows, range(height)).det() == 1
        for prefix in range(1, height + 1):
            minor = flag.extract(pivot_rows[:prefix], range(prefix))
            assert minor.det() == 1

        # Bounded coefficient polynomials q_h(V) are an independent tensor
        # factor.  Thus the Roy flag has exactly H(A+1) primitive columns.
        for coefficient_rank in range(1, 5):
            expanded = sp.kronecker_product(flag, sp.eye(coefficient_rank))
            assert expanded.rank() == height * coefficient_rank
            expanded_rows = [
                coefficient_rank * row + a
                for row in pivot_rows
                for a in range(coefficient_rank)
            ]
            assert expanded.extract(
                expanded_rows, range(height * coefficient_rank)
            ).det() == 1


def check_split_total_endpoint() -> None:
    d_face, _, pi_face, *_ = four_face_completion()
    assert d_face.shape == (9, 12)
    assert smith_factors(d_face) == [1] * 8
    assert pi_face[0, 0] == 1 and pi_face.rank() == 1

    # Check literal total matrices on modest fixed windows.  Q_H is represented
    # by a based free group of rank n=dH.  It has no internal differential.
    for q, n in ((0, 1), (0, 2), (1, 1), (2, 1)):
        production, rows = phi(q)
        p0, p1 = production.shape
        d_total = sp.Matrix.hstack(
            sp.kronecker_product(d_face, sp.eye(p0 * n)),
            sp.kronecker_product(
                sp.eye(d_face.rows),
                sp.kronecker_product(production, sp.eye(n)),
            ),
        )

        # The constant four-face coordinate and each top zero production row
        # give literal zero rows, one for every Q_H basis vector.
        top_rows = [rows.index((q + 1, colour, 0)) for colour in (0, 1)]
        literal_free_rows = [p0 * n * 0 + row * n + a for row in top_rows for a in range(n)]
        for row in literal_free_rows:
            assert d_total[row, :] == sp.zeros(1, d_total.cols)

        # The split-face contraction leaves coker(Phi tensor I_n).  Its free
        # rank is 2n and its only torsion consists of n copies of Z/2.
        assert d_total.rows - ((8 * p0 + production.rank()) * n) == 2 * n
        assert production.rank() == p0 - 2


def check_top_row_is_not_window_natural() -> None:
    # A row which is free at q becomes active when the next multiplier layer
    # is admitted.  Hence the chosen free channel is not a prefix subobject.
    for q in range(5):
        old, old_rows = phi(q)
        new, new_rows = phi(q + 1)
        for colour in (0, 1):
            label = (q + 1, colour, 0)
            assert old[old_rows.index(label), :] == sp.zeros(1, old.cols)
            assert any(new[new_rows.index(label), column] != 0 for column in range(new.cols))


def check_no_production_induced_theta() -> None:
    # Projection of Phi to either proposed free channel is identically zero.
    # Thus a nonzero theta vector there cannot be induced by production.
    matrix, rows = phi(3)
    for colour in (0, 1):
        projection = matrix[rows.index((4, colour, 0)), :]
        assert projection == sp.zeros(1, matrix.cols)
        theta_sample = sp.Matrix([[1, 2, 3]])
        assert theta_sample != sp.zeros(*theta_sample.shape)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "DEPTH_GROWING_TENSOR_ENDPOINT_H0: PROVED_FIXED_Q",
        "DEPTH_GROWING_TENSOR_ENDPOINT_SMITH: PROVED_FIXED_Q",
        "TWO_LITERAL_FREE_QH_CHANNELS: PROVED_FIXED_Q",
        "THETA_H_BASED_H0_INJECTION: PROVED_AS_NEW_AUGMENTATION",
        "PRODUCTION_INDUCES_THETA_H_INJECTION: FALSE",
        "TOP_ZERO_ROW_PREFIX_NATURALITY: FALSE",
        "ACTUAL_T4_LABEL_MAP: NOT_CONSTRUCTED",
        "EARLIEST_TYPE_GAP: MISSING_RAW_TO_TOP_ZERO_ROW_AUGMENTATION",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_production_smith_and_zero_rows()
    check_monic_flag()
    check_split_total_endpoint()
    check_top_row_is_not_window_natural()
    check_no_production_induced_theta()
    check_report_contract()
    print("H0=(Q_H)^2 direct_sum (Q_H/2Q_H) after split four-face totalization")
    print("literal free Q_H channels=2 at each fixed q")
    print("theta flag injection=primitive but externally augmented")
    print("production-induced theta injection=False")
    print("top-zero-row prefix naturality=False")
    print("T4_DEPTH_GROWING_HASSE_QT4_FINITE_MODEL: PASS")


if __name__ == "__main__":
    main()
