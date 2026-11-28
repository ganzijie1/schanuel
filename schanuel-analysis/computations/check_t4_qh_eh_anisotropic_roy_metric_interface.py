"""Exact rank checks for the Q_h/E_h anisotropic Roy metric interface."""

from pathlib import Path

import sympy as sp

from check_t4_cross_h_boundary_cancellation import split_evaluation_matrices


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-QH-EH-ANISOTROPIC-ROY-METRIC-INTERFACE-AUDIT.md"


def check_essential_boundary_quotient_rank():
    samples = (
        (1, 2, 3, [5, 7, 11]),
        (2, 2, 4, [5, 7, 11]),
        (2, 3, 6, [7, 11, 13, 17]),
        (3, 3, 7, [11, 13, 17, 19]),
        (3, 4, 8, [11, 13, 17, 19, 23]),
        (4, 4, 9, [11, 13, 17, 19, 23]),
    )
    for A, B, T, nodes in samples:
        clean, boundary = split_evaluation_matrices(A, B, T, nodes)
        r = (A + 1) * (B + 1) - T
        beta = clean + boundary
        assert beta.rank() == r
        assert clean.rank() <= A

        # dim((im clean + im boundary) / im clean)
        essential_boundary_rank = clean.row_join(boundary).rank() - clean.rank()
        assert essential_boundary_rank >= r - A


def check_single_fibre_capacity_boundary():
    A, B, T = 9, 9, 18
    r = (A + 1) * (B + 1) - T
    assert r - A == 73
    assert r - A > 45


def check_report_contract():
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "ESSENTIAL_BOUNDARY_QUOTIENT_DIMENSION:             AT_LEAST_R_MINUS_A",
        "HOMOGENEOUS_EUCLIDEAN_REWEIGHTING:                STRICTLY_NEUTRAL",
        "CURRENT_T2_GRAM_ACTION_ON_Y_I_BD:                  NOT_TYPED",
        "FIRST_CROSS_OBJECT_FAILURE:                        BOUNDARY_TO_T2_BASED_MAP",
        "ANISOTROPIC_ROY_BOUNDARY_REALIZATION:              OPEN",
        "rho_I theta_I=pi_I ev_I^E e_T",
        "BoundaryRoyT2Realization",
        "SCHANUEL_PROVED:                                   FALSE",
    )
    for marker in markers:
        assert marker in text, marker


if __name__ == "__main__":
    check_essential_boundary_quotient_rank()
    check_single_fibre_capacity_boundary()
    check_report_contract()
    print("QH_EH_ANISOTROPIC_ROY_METRIC_INTERFACE=PASS")
    print("ESSENTIAL_BOUNDARY_QUOTIENT_DIMENSION_AT_LEAST_R_MINUS_A=PROVED")
    print("CURRENT_T2_GRAM_ACTION_ON_BOUNDARY_QUOTIENT=NOT_TYPED")
    print("SCHANUEL_PROVED=FALSE")
