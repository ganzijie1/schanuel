#!/usr/bin/env python3
"""Audit actual-cell realizability of the minimal raw top-row coupling."""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from t4_actual_coupling_extraction_audit import emitted_endpoint_blocks
from check_t4_raw_top_row_augmentation_coupling import saturated_kernel_basis
from t4_canonical_homology_matched_core import (
    decorate,
    source_section,
    target_section,
)
from t4_production_conormal_window_embedding import (
    production_matrix,
    source_labels,
    target_labels,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ACTUAL-MINIMAL-COUPLING-REALIZATION-AUDIT.md"


def smith_factors(matrix: sp.MatrixBase) -> list[int]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    ]


def minimal_q2_rows() -> sp.Matrix:
    coupling = sp.zeros(5, 18)
    coupling[0, 8] = 1
    coupling[1, 11] = 1
    coupling[2, 2] = -1
    coupling[2, 11] = 1
    coupling[3, 0] = coupling[3, 2] = coupling[3, 5] = 1
    coupling[4, :] = sp.Matrix(
        [[0, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]]
    )
    return coupling


def literal_tail_coupling(q: int, face: str) -> tuple[sp.Matrix, sp.Matrix]:
    data = decorate(q, face)
    d_literal = sp.Matrix(data["d_literal"])
    j0 = sp.Matrix(data["j0"])
    s0 = target_section(data, face)
    s1 = source_section(data)
    coupling = (sp.eye(d_literal.rows) - s0 * j0) * d_literal * s1

    d_actual = sp.Matrix(data["d_actual"])
    shifted = list(range(0, d_actual.cols, 6))
    phi = d_actual.extract(range(d_actual.rows), shifted) / 3
    assert all(value.q == 1 for value in phi)
    return phi, coupling


def check_declared_actual_support() -> None:
    rows, labels, endpoint, p, c_emitted, _r = emitted_endpoint_blocks()
    assert endpoint.shape == (144, 1164)
    assert len(rows) == 16 and len(labels) == 18

    # In the declared split signed four-face endpoint, production/conormal
    # source cells have no boundary in nonconstant face targets.
    assert c_emitted == sp.zeros(*c_emitted.shape)
    assert c_emitted.shape == (16, 1056)
    lower_left = endpoint[16:, :108]
    assert lower_left == sp.zeros(*lower_left.shape)

    # Every actual conormal role column reaching the raw target is an integer
    # multiple of 3 Phi.  The primitive shifted-role section is 3 Phi.
    phi = production_matrix(rows, source_labels(2, modes=2, orders=3))
    assert p[:, ::6] == 3 * phi
    assert all(int(value) % 3 == 0 for value in p)

    # Every degree-one global-resolution block starting on P1 tensor F0 is
    # Phi tensor identity.  It therefore vanishes on ker(Phi) tensor F0 and
    # cannot detect the required production-kernel directions.
    kernel = sp.Matrix.hstack(*phi.nullspace())
    assert kernel.shape == (18, 4)
    fibre_rank = 3
    production_fibre = sp.kronecker_product(phi, sp.eye(fibre_rank))
    kernel_fibre = sp.kronecker_product(kernel, sp.eye(fibre_rank))
    assert production_fibre * kernel_fibre == sp.zeros(48, 12)

    # The graph-conormal identity arrow has relation degree 1 -> 0 while
    # retaining production degree 1.  It is a total-degree 2 -> 1 block, not
    # the missing production-degree 1 -> 0 coupling.
    hasse_rank = 2
    graph_identity = sp.eye(hasse_rank)
    graph_on_p1 = sp.kronecker_product(sp.eye(phi.cols), graph_identity)
    assert graph_on_p1.shape == (36, 36)
    assert phi.shape == (16, 18)


def check_closest_literal_tail() -> None:
    minimal = minimal_q2_rows()
    for face in ("B", "R"):
        for q in range(1, 7):
            phi, coupling = literal_tail_coupling(q, face)
            combined = phi.col_join(coupling)
            factors = smith_factors(combined)
            assert combined.rank() == phi.cols
            assert factors == [1] * (phi.cols - q - 1) + [2] * (q + 1)

        phi, coupling = literal_tail_coupling(2, face)
        kernel = saturated_kernel_basis(phi)
        assert (coupling * kernel).rank() == 4
        assert smith_factors(coupling * kernel) == [1, 1, 2, 2]
        # The existing literal tail does not even contain the five-row repair
        # as a rational row subspace.
        assert coupling.col_join(minimal).rank() > coupling.rank()


def smith_coordinate_coupling(q: int) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix]:
    """Universal normal-form model for the 2q+1-row minimal coupling."""
    target_rank = 4 * q + 8
    source_rank = 6 * q + 6
    rank = 4 * q + 6

    smith = sp.zeros(target_rank, source_rank)
    for i in range(rank - 1):
        smith[i, i] = 1
    smith[rank - 1, rank - 1] = 2

    # Kernel-coordinate rows followed by the one torsion-coordinate row.
    coupling = sp.zeros(2 * q + 1, source_rank)
    for offset, column in enumerate(range(rank, source_rank)):
        coupling[offset, column] = 1
    coupling[-1, rank - 1] = 1
    graph = smith.col_join(coupling)

    # One unit source collar on the old Smith-2 target row removes the third
    # free complement while preserving the two literal zero target rows.
    collar = sp.zeros(graph.rows, 1)
    collar[rank - 1, 0] = 1
    boundary = graph.row_join(collar)
    return smith, coupling, boundary


def check_all_q_smith_formula() -> None:
    for q in range(9):
        phi = production_matrix(
            target_labels(q, ordinary_order=1, colours=1),
            source_labels(q, modes=2, orders=3),
        )
        expected_phi = [1] * (4 * q + 5) + [2]
        assert smith_factors(phi) == expected_phi

        smith, coupling, boundary = smith_coordinate_coupling(q)
        assert coupling.rows == 2 * q + 1
        assert smith_factors(smith.col_join(coupling)) == [1] * (6 * q + 6)
        assert smith_factors(boundary) == [1] * (6 * q + 7)
        assert boundary.rows - boundary.rank() == 2


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "ACTUAL_SPLIT_FOUR_FACE_LOWER_LEFT_COUPLING: ZERO",
        "GLOBAL_RESOLUTION_PRODUCTION_KERNEL_DETECTION: IMPOSSIBLE",
        "DUAL_GRAPH_CONORMAL_BIDEGREE_MATCH: FALSE",
        "LITERAL_TAIL_Q2_PRIMITIVE_REALIZATION: FALSE",
        "LITERAL_TAIL_RESIDUAL_SMITH_Q2: (2,2,2)",
        "ALL_Q_SMITH_MINIMAL_COUPLING_ROWS: 2q+1",
        "ALL_Q_FORMULA_ACTUAL_LABEL_OWNER: MISSING",
        "ACTUAL_T4_MINIMAL_COUPLING_REALIZATION: NOT_CONSTRUCTED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_declared_actual_support()
    check_closest_literal_tail()
    check_all_q_smith_formula()
    check_report_contract()
    print("actual split four-face lower-left coupling=0")
    print("global-resolution P1xF0 blocks kill production kernel")
    print("dual graph-conormal identity has total degree 2->1")
    print("literal B/R tails retain (Z/2)^(q+1), q=1..6")
    print("all-q Smith-coordinate minimal rows=2q+1")
    print("actual label owner for Smith rows=missing")
    print("T4_ACTUAL_MINIMAL_COUPLING_REALIZATION: PASS")


if __name__ == "__main__":
    main()
