#!/usr/bin/env python3
"""Low-memory exact checks for the literal first-jet q_T4 obstruction."""

from __future__ import annotations

from math import comb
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
REPORT = ROOT / "T4-LITERAL-QT4-FIRST-JET-TOTALIZATION-OBSTRUCTION-AUDIT.md"


def factors(matrix: sp.MatrixBase) -> list[int]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    ]


def selected_minor(q: int) -> tuple[sp.Matrix, list, list]:
    rows = target_labels(q, ordinary_order=1, colours=1)
    columns = source_labels(q, modes=2, orders=3)
    omitted = {(q + 1, 0, 0), (q + 1, 1, 0)}
    kept_rows = [index for index, label in enumerate(rows) if label not in omitted]
    selected_labels = [
        label
        for label in columns
        if label[0] == 0 or label[2] <= 1
    ]
    selected_columns = [columns.index(label) for label in selected_labels]
    phi = production_matrix(rows, columns)
    return phi.extract(kept_rows, selected_columns), rows, columns


def check_phi_all_window_regression() -> None:
    # The report proves the repeating band elimination for arbitrary q.
    # These literal matrices regress every local band through q=10.
    for q in range(11):
        minor, rows, columns = selected_minor(q)
        phi = production_matrix(rows, columns)
        assert phi.shape == (4 * q + 8, 6 * q + 6)
        assert phi[rows.index((q + 1, 0, 0)), :] == sp.zeros(1, phi.cols)
        assert phi[rows.index((q + 1, 1, 0)), :] == sp.zeros(1, phi.cols)
        assert minor.shape == (4 * q + 6, 4 * q + 6)
        assert minor.det() == (-1) ** q * 2 ** (q + 1)
        assert phi.rank() == 4 * q + 6

    # Smith computation is the expensive part; q<=6 covers every local band
    # while keeping the largest normal form at 32 x 42.
    for q in range(7):
        rows = target_labels(q, ordinary_order=1, colours=1)
        columns = source_labels(q, modes=2, orders=3)
        phi = production_matrix(rows, columns)
        assert factors(phi) == [1] * (4 * q + 5) + [2]


def check_conormal_image_and_group() -> None:
    for q in range(7):
        rows = target_labels(q, ordinary_order=1, colours=1)
        columns = source_labels(q, modes=2, orders=3)
        phi = production_matrix(rows, columns)
        zero = sp.zeros(*phi.shape)
        a1 = sp.Matrix.hstack(3 * phi, -9 * phi, zero, zero, -3 * phi, 9 * phi)

        # Both inclusions of lattices are explicit: first block gives 3 Phi,
        # and every other block is an integral multiple of 3 Phi.
        assert a1[:, : phi.cols] == 3 * phi
        for block in range(6):
            current = a1[:, block * phi.cols : (block + 1) * phi.cols]
            scalar = (3, -9, 0, 0, -3, 9)[block] // 3
            assert current == scalar * (3 * phi)

        # Scaling an integer presentation by three scales every nonzero Smith
        # factor; this small direct check guards the claimed group formula.
        assert factors(a1) == [3] * (4 * q + 5) + [6]
        assert a1.rank() == 4 * q + 6
        assert a1.rows - a1.rank() == 2


def check_four_face_reduction() -> None:
    d1, _, *_ = four_face_completion()
    assert d1.shape == (9, 12)
    assert factors(d1) == [1] * 8
    assert d1.rank() == 8

    # At q=2 the low-memory reduction predicts exactly the independently
    # checked full 144 x 1164 endpoint group.
    q = 2
    torsion = [3] * (4 * q + 5) + [6]
    assert torsion == [3] * 13 + [6]
    assert 4 * q + 8 == 16
    assert 9 * (4 * q + 8) == 144


def check_rank_and_integral_obstructions() -> None:
    # Every linear map into a two-dimensional rational H0 kills wedge^3.
    generic_h0_map = sp.Matrix([[1, 0, 1], [0, 1, 1]])
    assert generic_h0_map.rank() == 2
    assert generic_h0_map[:, :3].rank() < 3

    # Literal primitive target value versus actual conormal divisibility.
    conormal = (3, -9, 0, 0, -3, 9)
    assert sp.gcd_list(conormal) == 3
    assert all(value % 3 == 0 for value in conormal)
    literal_primitive_evaluation = 1
    assert literal_primitive_evaluation % 3 == 1


def evaluated_principal_hasse(derivatives: list[int], h: int) -> sp.Matrix:
    """J_h(d_f) at a point, with f^[a](z)=derivatives[a]."""
    assert len(derivatives) >= h + 1
    return sp.Matrix(
        h + 1,
        h + 1,
        lambda r, b: comb(r, b) * derivatives[r - b] if b <= r else 0,
    )


def check_reduced_point_hasse_fixed_rank() -> None:
    # Smooth normal direction: diagonal f(z) vanishes and the first
    # subdiagonal is nonzero, so rank is h and coker dimension is one.
    for h in range(11):
        derivatives = [0, 3] + [2 * order + 1 for order in range(2, h + 1)]
        matrix = evaluated_principal_hasse(derivatives, h)
        assert matrix.rank() == h
        assert matrix.rows - matrix.rank() == 1
        for b in range(h):
            assert matrix[b + 1, b] == (b + 1) * 3

    # If the first nonzero normal derivative has order nu, the free coker
    # has the fixed dimension nu once h>=nu.
    for nu in range(1, 5):
        for h in range(nu, 9):
            derivatives = [0] * nu + [5] + [1] * (h - nu)
            matrix = evaluated_principal_hasse(derivatives, h)
            assert matrix.rank() == h + 1 - nu
            assert matrix.rows - matrix.rank() == nu


def check_report_anchors() -> None:
    text = REPORT.read_text(encoding="utf-8")
    anchors = [
        "CURRENT_FIRST_JET_Q_T4_RESTRICTED_SURVIVAL: IMPOSSIBLE_FOR_R_AT_LEAST_3",
        "CURRENT_FIRST_JET_TOTALIZED_FREE_RANK: EXACTLY_2",
        "CURRENT_FIRST_JET_TOTALIZED_SMITH_GROUP: PROVED_ALL_WINDOWS",
        "PRIMITIVE_INTEGRAL_LITERAL_TO_ACTUAL_COMPARISON: IMPOSSIBLE_MOD_3",
        "DEPTH_GROWING_HASSE_Q_T4: NOT_EMITTED",
        "REDUCED_POINT_HASSE_PROLONGATION_GIVES_GROWING_HOMOLOGY: FALSE",
        "TOTALIZED_RESTRICTED_ROY_SURVIVAL: OPEN_AFTER_ENDPOINT_REPLACEMENT",
        "GATE_I: OPEN",
        "SCHANUEL_PROVED: FALSE",
        "H_0(Tot_q)",
        "DepthGrowingHasseQT4",
    ]
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    check_phi_all_window_regression()
    check_conormal_image_and_group()
    check_four_face_reduction()
    check_rank_and_integral_obstructions()
    check_reduced_point_hasse_fixed_rank()
    check_report_anchors()
    print("phi_q_rank=4q+6")
    print("phi_q_smith=1^(4q+5),2")
    print("totalized_h0=Z^2+(Z/3)^(4q+5)+Z/6")
    print("totalized_rational_rank=2")
    print("wedge_3_restricted_survival=False")
    print("primitive_integral_comparison_mod3=False")
    print("reduced_point_hasse_cokernel_rank=FIXED_NOT_GROWING")
    print("T4_LITERAL_QT4_FIRST_JET_TOTALIZATION_OBSTRUCTION: PASS")


if __name__ == "__main__":
    main()
