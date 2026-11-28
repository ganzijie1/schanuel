"""Low-memory checker for the HNF-relative mark map and k=2 audit."""

from __future__ import annotations

from pathlib import Path

import sympy as sp

from check_t4_relative_node_adjunction_actual_orbit_edge import M1, Q
from check_t4_varying_qt_rational_edge_correspondence import build_pair


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-HNF-RELATIVE-MARK-ATTACHMENT-AND-K2-OWNER-AUDIT.md"


def to_sympy(matrix) -> sp.Matrix:
    return sp.Matrix(
        matrix.nrows(),
        matrix.ncols(),
        lambda row, column: int(matrix[row, column]),
    )


def check_based_chain_map() -> None:
    pair = build_pair()
    source_upper = pair[4]
    x_source = to_sympy(pair[7])
    rank = x_source.rows
    assert rank == 22

    row = sp.zeros(1, rank)
    row[0, 11] = 1
    assert row * x_source == 2 * row

    b_unit = Q * M1.subs({sp.Symbol("U"): 1})
    e_z = sp.eye(6)[:, 1]
    v = 9 * Q * e_z
    y = sp.Matrix([2, 3, -1])
    assert v == sp.Matrix([-27, 2916, 1908])
    assert b_unit * y == 2 * v

    f0 = v * row
    f1 = y * row
    assert b_unit * f1 == f0 * x_source
    e11 = sp.eye(rank)[:, 11]
    assert f0 * e11 == v

    # The marked target class has exact order two.
    inverse_coordinate = b_unit.inv() * v
    denominators = [entry.q for entry in inverse_coordinate]
    assert sp.ilcm(*denominators) == 2

    # Recover the literal monomial coefficient label of the old HNF mark.
    denominator, hnf_basis = source_upper
    assert denominator == 16
    coefficient_numerators = [int(hnf_basis[11, degree]) for degree in range(22)]
    expected = [0] * 22
    for degree, value in ((11, 1), (13, 3), (15, 90), (17, 534), (19, 4405), (21, 10263)):
        expected[degree] = value
    assert coefficient_numerators == expected
    assert coefficient_numerators[:3] == [0, 0, 0]
    assert any(coefficient_numerators[3:])


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "OLD_HNF_TO_RELATIVE_ORBIT_BASED_CHAIN_MAP: CONSTRUCTED",
        "OLD_HNF_MARK_IMAGE: 9*[Z]",
        "OLD_HNF_MARK_IMAGE_ORDER: 2",
        "OLD_HNF_TO_TOY_COEFFICIENT_NATURAL_TRUNCATION: ZERO",
        "FUNCTORIAL_HNF_TO_ROY_LABEL_DICTIONARY: NOT_CONSTRUCTED",
        "K2_FIXED_LABELS_INSIDE_ASYMPTOTIC_ROY_HALO: TRUE",
        "K2_SAME_SELECTED_PN_SMALLNESS: TRUE",
        "K2_FIXED_TOY_PSTAR_SMALLNESS_FROM_ROY: FALSE",
        "UNIT_STEP_FINITE_FIBER_EQUALS_FLOW_COMPATIBLE_ANALYTIC_FIBER: FALSE",
        "UNIFORM_RELATIVE_NODE_EDGE_FOR_SELECTED_PN: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_based_chain_map()
    check_report_contract()
    print("T4_HNF_RELATIVE_MARK_ATTACHMENT_AND_K2_OWNER=PASS")
    print("OLD_HNF_MARK_MAPS_TO_9Z=TRUE; IMAGE_ORDER=2")
    print("NATURAL_LOW_DEGREE_COEFFICIENT_TRUNCATION=ZERO")
    print("K2_GENERAL_SELECTED_PN_OWNER=TRUE; FIXED_PSTAR_OWNER=FALSE")
    print("UNIFORM_SELECTED_PN_RELATIVE_EDGE=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
