#!/usr/bin/env python3
"""Exact checks for the adjacent Wronskian/Common--Roy comparison audit."""

from functools import reduce
from itertools import combinations
from math import factorial, gcd

import sympy as sp


def gcd_list(values):
    return reduce(gcd, (abs(int(v)) for v in values), 0)


def maximal_minors(matrix, size):
    rows = range(matrix.rows)
    cols = range(matrix.cols)
    values = []
    for rr in combinations(rows, size):
        for cc in combinations(cols, size):
            values.append(matrix.extract(rr, cc).det())
    return values


def cofactor_vector(B, J):
    """Signed maximal-minor kernel vector for an (s+1)-column chart."""
    s = B.rows
    x = sp.zeros(B.cols, 1)
    for k, col in enumerate(J):
        remaining = tuple(j for j in J if j != col)
        x[col] = (-1) ** (s + k) * B[:, remaining].det()
    return x


def check_wronskian_adjacent_ratio():
    z = sp.symbols("z")
    q = sp.exp(z + z**2)
    for r in range(2, 7):
        W = sp.Matrix(
            [[sp.diff(z**j * q, z, i).subs(z, 0) for j in range(r)]
             for i in range(r)]
        )
        W_prev = W[: r - 1, : r - 1]
        assert sp.simplify(W.det() / W_prev.det()) == factorial(r - 1)


def check_one_chart_no_go():
    B = sp.Matrix([[1, 0, 0]])
    expected = {0: 6, 1: 1, 2: 2, 3: 3}
    fixed_restrictions = []
    for m, wanted in expected.items():
        c = sp.Matrix([[0, 6, m]])
        A = B.col_join(c)
        fixed_restrictions.append((B[:, :2], A[:, :2]))
        assert A[:, :2].det() == 6
        gB = gcd_list(maximal_minors(B, 1))
        gA = gcd_list(maximal_minors(A, 2))
        assert gA // gB == wanted
    for restriction in fixed_restrictions[1:]:
        assert restriction == fixed_restrictions[0]


def check_complete_cofactor_cover():
    B = sp.Matrix([[1, 0, 1, 0], [0, 1, 0, 1]])
    c = sp.Matrix([[0, 0, 6, 10]])
    A = B.col_join(c)
    s = B.rows
    gB = gcd_list(maximal_minors(B, s))
    gA = gcd_list(maximal_minors(A, s + 1))
    assert (gB, gA, gA // gB) == (1, 2, 2)

    charts = list(combinations(range(B.cols), s + 1))
    normalized = []
    values = []
    for J in charts:
        x = cofactor_vector(B, J)
        assert B * x == sp.zeros(B.rows, 1)
        assert all(int(v) % gB == 0 for v in x)
        y = x / gB
        det_AJ = A[:, J].det()
        assert (c * x)[0] == det_AJ
        assert (c * y)[0] == det_AJ // gB
        normalized.append(y)
        values.append(int((c * y)[0]))

    assert values == [6, 10, -6, -10]
    assert gcd_list(values) == gA // gB == 2

    # The first two charts give 2*6-10=2.
    y_cert = 2 * normalized[0] - normalized[1]
    assert B * y_cert == sp.zeros(B.rows, 1)
    assert (c * y_cert)[0] == 2


def check_based_line_vs_evaluation_square():
    # A primitive based line isomorphism sends 1 to +/-1.  It cannot make
    # evaluation w commute with evaluation 3 unless w=+/-3.
    w = sp.Rational(1, 100)
    assert w not in (3, -3)
    required_multiplier = sp.Rational(3, 1) / w
    assert required_multiplier == 300


def check_document_contract():
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    text = (root / "T4-SIXTERM-ADJACENT-WRONSKIAN-COMMONROY-COMPARISON-AUDIT.md").read_text(
        encoding="utf-8"
    )
    anchors = [
        "ABSTRACT_BASED_RELATIVE_LINE_ISOMORPHISM:      TAUTOLOGICAL",
        "ONE_WRONSKIAN_CHART_DETERMINES_a_N:             FALSE",
        "COMPLETE_ACTUAL_COFACTOR_COVER_DETERMINES_a_N:  PROVED",
        "SUBCRITICAL_NORM_OF_THAT_SYNTHESIS:              OPEN / EXACT FREA TARGET",
        "ActualAdjacentCofactorSynthesis(N,p,P_N)",
        "SCHANUEL_PROVED:                                 FALSE",
    ]
    for anchor in anchors:
        assert anchor in text


def main():
    check_wronskian_adjacent_ratio()
    check_one_chart_no_go()
    check_complete_cofactor_cover()
    check_based_line_vs_evaluation_square()
    check_document_contract()
    print("T4_SIXTERM_ADJACENT_WRONSKIAN_COMMONROY_COMPARISON_AUDIT: PASS")
    print("ABSTRACT_BASED_LINE_COMPARISON: TAUTOLOGICAL")
    print("ONE_WRONSKIAN_CHART_DETERMINES_COMMONROY_GENERATOR: FALSE")
    print("COMPLETE_COFACTOR_GCD_AND_BEZOUT_SYNTHESIS: PROVED")
    print("MINIMAL_REMAINING_INTERFACE: ACTUAL_ADJACENT_COFACTOR_SHORTNESS_FREA")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
