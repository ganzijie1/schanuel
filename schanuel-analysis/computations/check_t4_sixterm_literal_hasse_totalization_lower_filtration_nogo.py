#!/usr/bin/env python3
"""Regression checks for the literal Hasse/lower-filtration no-go audit."""

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "T4-SIXTERM-LITERAL-HASSE-TOTALIZATION-LOWER-FILTRATION-NOGO-AUDIT.md"


def relation_matrix(h: int) -> sp.Matrix:
    return sp.Matrix(
        h + 1,
        h + 1,
        lambda r, b: r if r == b + 1 else 0,
    )


def translation_matrix(h: int, a: int) -> sp.Matrix:
    return sp.Matrix(
        h + 1,
        h + 1,
        lambda k, i: sp.binomial(i, k) * a ** (i - k) if k <= i else 0,
    )


def relation_power_matrix(h: int, nu: int) -> sp.Matrix:
    """J_h(x**nu) evaluated at x=0 for delta=d/dx."""
    return sp.Matrix(
        h + 1,
        h + 1,
        lambda r, b: sp.factorial(r) // sp.factorial(b)
        if r == b + nu
        else 0,
    )


def check_cutoff(h: int) -> None:
    r = relation_matrix(h)
    assert r.rank() == h
    assert len(r.nullspace()) == 1
    left_kernel = r.T.nullspace()
    assert len(left_kernel) == 1
    assert left_kernel[0] == sp.eye(h + 1)[:, 0]

    c = translation_matrix(h, 3)
    c_inv = translation_matrix(h, -3)
    assert c.det() == 1
    assert c * c_inv == sp.eye(h + 1)
    assert c_inv * c == sp.eye(h + 1)

    # A based coordinate change cannot increase the descended functional
    # space.  Conjugation is used only to make this invariance explicit.
    r_translated = c * r * c_inv
    assert r_translated.rank() == h
    assert len(r_translated.T.nullspace()) == 1

    # Any descended map has rank at most one, so exterior degree two dies.
    descended_basis = sp.Matrix.hstack(*left_kernel)
    assert descended_basis.rank() == 1
    if h >= 1:
        assert descended_basis.rank() < 2

    for nu in range(1, h + 4):
        r_nu = relation_power_matrix(h, nu)
        expected_coker_rank = min(nu, h + 1)
        assert r_nu.rank() == h + 1 - expected_coker_rank
        left = r_nu.T.nullspace()
        assert len(left) == expected_coker_rank
        expected = [sp.eye(h + 1)[:, i] for i in range(expected_coker_rank)]
        assert left == expected


def check_audit_anchors() -> None:
    text = AUDIT.read_text(encoding="utf-8")
    anchors = (
        "UNIVERSAL_REDUCED_ARBITRARY_RELATION_DESCENT:       FALSE",
        "SMOOTH_PRINCIPAL_DESCENDED_HASSE_RANK:              1",
        "CURRENT_LITERAL_QT4_DESCENDED_FREE_RANK:            2",
        "FULL_ETA_PACKET_IN_CURRENT_LITERAL_ENDPOINT:         IMPOSSIBLE FOR h>=2",
        "FORMAL_LOWER_FILTRATION_ATTACHMENT_FROM_TOP_SYMBOL: FALSE",
        "DEPTH_GROWING_NONREDUCED_ATTACHMENT:                 OPEN",
        "SAME_COLUMNS_COMMONROY_SMALLNESS:                    OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
        "ell R_h=0",
        "S/(p^(h+1))",
        "dim_Q coker J_h(x^nu)|_0=min(nu,h+1)",
        "nu>=h+1",
    )
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    for h in range(0, 13):
        check_cutoff(h)
    check_audit_anchors()
    print("T4_SIXTERM_LITERAL_HASSE_TOTALIZATION_LOWER_FILTRATION_NOGO: PASS")


if __name__ == "__main__":
    main()
