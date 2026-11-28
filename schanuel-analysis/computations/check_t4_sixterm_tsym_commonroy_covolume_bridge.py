#!/usr/bin/env python3
"""Checks for the TSym Hodge/Common--Roy covolume bridge audit."""

from pathlib import Path

import sympy as sp


def check_fixed_determinant_variable_quotient():
    for t in (2, 3, 5, 11):
        G = sp.diag(sp.Integer(t) ** 2, sp.Rational(1, t**2), 1)
        assert G.det() == 1
        assert G[0, 0] == t**2


def check_adjacent_unit_smith_unbounded_covolume():
    for H in (1, 2, 5, 13):
        B = sp.Matrix([[1, -H]])
        c = sp.Matrix([[0, 1]])
        A = B.col_join(c)
        assert A.det() == 1
        assert sp.gcd_list(list(B)) == 1
        a = 1
        covol_squared = sp.Rational(a * a * (B * B.T).det(), (A * A.T).det())
        assert covol_squared == H**2 + 1
        kernel = B.nullspace()
        assert kernel == [sp.Matrix([H, 1])]


def check_metrized_exact_sequence_factorization():
    # A nonorthogonal Gram on H=span(e0,e1,e2), with transverse span(e1,e2).
    G = sp.Matrix([[7, 2, 1], [2, 5, 1], [1, 1, 3]])
    G_T = G[1:, 1:]
    # Quotient Gram is the Schur complement, not the coordinate entry G[0,0].
    cross = G[0, 1:]
    G_Q = sp.simplify(G[0, 0] - (cross * G_T.inv() * cross.T)[0])
    assert G.det() == sp.simplify(G_T.det() * G_Q)
    assert G_Q != G[0, 0]


def check_homogeneity_and_budget():
    for h in range(1, 8):
        d = 3
        rank_one_weight = d
        top_weight = d ** (h + 1)
        transverse_weight = d**h
        assert top_weight == rank_one_weight * transverse_weight
    rho = sp.Rational(3, 5)
    u = sp.Rational(27, 20)
    assert 2 * rho == sp.Rational(6, 5)
    assert u - 2 * rho == sp.Rational(3, 20)


def check_document_contract():
    root = Path(__file__).resolve().parents[1]
    text = (root / "T4-SIXTERM-TSYM-COMMONROY-COVOLUME-BRIDGE-AUDIT.md").read_text(
        encoding="utf-8"
    )
    anchors = [
        "DIRECT_TSYM_DETERMINANT_IMPLIES_COVOL_Q_N:         FALSE",
        "MINIMAL_MISSING_MAP:                               DIAGRAM (0.3)",
        "ACTUAL_RELATION_CONDITIONED_Q_VEC:                NOT CONSTRUCTED",
        "TRANSVERSE_RANK_h_COVOLUME_COMPARISON:            NOT CONSTRUCTED",
        "LITERAL_CHART_AFTER_COVOL_Q_N:                     AUTOMATIC BY CAUCHY--BINET",
        "Theta_H,N:Q_N^vec -> H_h",
        "SCHANUEL_PROVED:                                   FALSE",
    ]
    for anchor in anchors:
        assert anchor in text


def main():
    check_fixed_determinant_variable_quotient()
    check_adjacent_unit_smith_unbounded_covolume()
    check_metrized_exact_sequence_factorization()
    check_homogeneity_and_budget()
    check_document_contract()
    print("T4_SIXTERM_TSYM_COMMONROY_COVOLUME_BRIDGE_AUDIT: PASS")
    print("TSYM_HODGE_DETERMINANT_COST: O(h^2)")
    print("DIRECT_BOUND_FOR_COMMONROY_COVOLUME: FALSE")
    print("MISSING_OBJECT: ACTUAL_VECTOR_QUOTIENT_EXACT_SEQUENCE")
    print("MISSING_BASED_MAP: THETA_H_WITH_TRANSVERSE_AND_ZEROTH_COORDINATES")
    print("CAUCHY_BINET_CHART_AFTER_COVOLUME: AUTOMATIC")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
