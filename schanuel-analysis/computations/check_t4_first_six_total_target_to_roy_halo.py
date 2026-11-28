#!/usr/bin/env python3
"""Exact typed comparison of actual first-six rows and the R2 B3 halo."""

from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_t4_actual_endpoint_finite_ski_audit import (  # noqa: E402
    COEFFICIENTS,
    build_endpoint,
)
from check_t4_r2_h3_normalized_evaluation_compatible_ski import (  # noqa: E402
    prolongation,
)
from check_t4_relative_droc_unimodular_extension import (  # noqa: E402
    semantic_row,
)
from t4_actual_evaluation_row_intertwining import evaluation_row  # noqa: E402
from t4_production_conormal_window_embedding import (  # noqa: E402
    target_labels,
)


ACTUAL_FIRST_SIX = (
    (0, 0, 0),
    (0, 0, 1),
    (0, 1, 0),
    (0, 1, 1),
    (1, 0, 0),
    (1, 0, 1),
)
B3 = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))


def l1(row: sp.MatrixBase) -> sp.Rational:
    return sum(abs(value) for value in row)


def check_labels_and_literal_fixed_node_failure() -> None:
    for window in range(5):
        rows = target_labels(window, ordinary_order=1, colours=1)
        assert tuple(rows[:6]) == ACTUAL_FIRST_SIX

    actual_order_profile = tuple(
        sum(label[2] == order for label in ACTUAL_FIRST_SIX)
        for order in range(3)
    )
    b3_order_profile = tuple(
        sum(sum(label) == order for label in B3) for order in range(3)
    )
    assert actual_order_profile == (3, 3, 0)
    assert b3_order_profile == (1, 2, 3)

    # On q=0 the target has two degree coordinates in every (colour,jet)
    # block.  A fixed-node ordinary row has profile (1,u), while h has three
    # incompatible ratios -2, 1 and 0.
    rows = target_labels(0, ordinary_order=1, colours=1)
    h = sp.zeros(1, len(rows))
    for index, value in enumerate(COEFFICIENTS):
        h[0, index] = value
    u, c00, c01, c10, c11 = sp.symbols("u c00 c01 c10 c11")
    candidate = (
        c00 * evaluation_row(rows, u, 0, 0)
        + c01 * evaluation_row(rows, u, 0, 1)
        + c10 * evaluation_row(rows, u, 1, 0)
        + c11 * evaluation_row(rows, u, 1, 1)
    )
    equations = [sp.expand(candidate[0, i] - h[0, i]) for i in range(len(rows))]
    assert sp.solve(equations, (u, c00, c01, c10, c11), dict=True) == []


def check_quadratic_comparison_and_cubic_witness() -> None:
    x1, x2 = sp.symbols("X1 X2")
    monomials = (1, x1, x2, x1**2, x1 * x2, x2**2)
    node = {x1: 3, x2: 3}
    jet = sp.Matrix(
        [
            [sp.diff(monomial, x1, beta[0], x2, beta[1]).subs(node)
             for monomial in monomials]
            for beta in B3
        ]
    )
    expected = sp.Matrix(
        [
            [1, 3, 3, 9, 9, 9],
            [0, 1, 0, 6, 3, 0],
            [0, 0, 1, 0, 3, 6],
            [0, 0, 0, 2, 0, 0],
            [0, 0, 0, 0, 1, 0],
            [0, 0, 0, 0, 0, 2],
        ]
    )
    assert jet == expected
    assert jet.det() == 4

    h = sp.Matrix([COEFFICIENTS])
    truncated_row = h * jet.inv()
    assert truncated_row == sp.Matrix(
        [[1, -1, -6, sp.Rational(-3, 2), 10, sp.Rational(29, 2)]]
    )
    assert l1(truncated_row) == 34
    cleared = 2 * truncated_row
    assert cleared == sp.Matrix([[2, -2, -12, -3, 20, 29]])
    assert l1(cleared) == 68

    polynomial = sp.expand((x1 - 3) ** 3)
    jets = sp.Matrix(
        [sp.diff(polynomial, x1, beta[0], x2, beta[1]).subs(node) for beta in B3]
    )
    assert jets == sp.zeros(6, 1)
    poly = sp.Poly(polynomial, x1, x2)
    low_coefficients = sp.Matrix(
        [poly.coeff_monomial(monomial) for monomial in monomials]
    )
    assert low_coefficients == sp.Matrix([-27, 27, 0, -9, 0, 0])
    assert (h * low_coefficients)[0] == 27
    all_coefficients = [-27, 27, -9, 1]
    assert sum(abs(value) for value in all_coefficients) == 64


def check_graph_conormal_heights() -> None:
    p1_values = {(0, 0): 0, (1, 0): 3, (2, 0): 7}
    p2_values = {(0, 0): 0, (0, 1): 3, (0, 2): 7}
    j1 = prolongation(p1_values)
    j2 = prolongation(p2_values)
    h = sp.Matrix([COEFFICIENTS])
    q1 = -h * j1
    q2 = -h * j2
    assert q1 == sp.Matrix([[-6, 0, 6, 0, 0, 0]])
    assert q2 == sp.Matrix([[-5, 6, -12, 0, 0, 0]])
    graph = sp.Matrix.hstack(j1, j2).col_join(sp.eye(12))
    completed = h.row_join(q1).row_join(q2)
    assert completed * graph == sp.zeros(1, 12)
    assert l1(h) == 10
    assert l1(q1) + l1(q2) == 35
    assert l1(completed) == 45
    assert max(abs(value) for value in completed) == 12


def check_relative_correction_stability() -> None:
    semantic = {}
    ledgers = {}
    for window in range(5):
        rows, labels, _, a1, _, endpoint = build_endpoint(window)
        owner_index = rows.index((0, 0, 0))
        h = sp.zeros(1, endpoint.rows)
        for index, value in enumerate(COEFFICIENTS):
            h[0, index] = value
        lowest = sp.zeros(1, endpoint.rows)
        lowest[0, owner_index] = 1
        residual = sp.Matrix((h - lowest) * endpoint)
        assert all(int(value) % 3 == 0 for value in residual)
        correction = residual / 3
        values = [abs(int(value)) for value in correction if value]
        ledgers[window] = (len(values), max(values), sum(values))
        semantic[window] = semantic_row(window, rows, labels, a1, correction)

    assert ledgers[0] == (24, 18, 168)
    assert all(ledgers[window] == (40, 18, 232) for window in range(1, 5))
    assert all(semantic[window] == semantic[1] for window in range(2, 5))
    assert set(semantic[0]).issubset(set(semantic[1]))
    assert all(entry[0] == "R" and entry[1] == 0 for entry in semantic[1])
    production_labels = {entry[2] for entry in semantic[1]}
    assert {label[0] for label in production_labels} == {0, 1}
    assert {entry[3] for entry in semantic[1]} == {0, 1, 4, 5}


def check_report() -> None:
    report = (
        ROOT / "T4-FIRST-SIX-TOTAL-TARGET-TO-ROY-HALO-AUDIT.md"
    ).read_text(encoding="utf-8")
    required = (
        "LITERAL LABELLED IDENTIFICATION                         FALSE",
        "QUADRATIC-TRUNCATION SIX-BY-SIX COMPARISON              EXPLICIT",
        "MINIMAL CUBIC SAME-OBJECT WITNESS                       (X1-3)^3",
        "ACTUAL q>=1 RELATIVE CORRECTION SEMANTICALLY STABLE      PROVED",
        "ACTUAL SAME-OBJECT DROC                                  OPEN",
        "SCHANUEL PROVED                                          FALSE",
    )
    for marker in required:
        assert marker in report, marker


def main() -> None:
    check_labels_and_literal_fixed_node_failure()
    check_quadratic_comparison_and_cubic_witness()
    check_graph_conormal_heights()
    check_relative_correction_stability()
    check_report()
    print("T4_FIRST_SIX_TOTAL_TARGET_TO_ROY_HALO=PASS")
    print("ACTUAL_FIRST_SIX_LABELS=EXPLICIT_PRODUCTION_COORDINATES")
    print("R2_B3_LABELS=EXPLICIT_ORBIT_MULTIINDICES")
    print("LITERAL_LABELLED_IDENTIFICATION=False")
    print("QUADRATIC_TRUNCATION_COMPARISON_DETERMINANT=4")
    print("QUADRATIC_TRUNCATION_ROW_L1=34")
    print("MINIMAL_CUBIC_WITNESS=(X1-3)^3")
    print("CUBIC_WITNESS_B3_JETS_ZERO=True")
    print("CUBIC_WITNESS_FIRST_SIX_READ=27")
    print("GRAPH_CONORMAL_CORRECTION_L1=35")
    print("GRAPH_CONORMAL_COMPLETED_L1=45")
    print("ACTUAL_Q_GE_1_RELATIVE_CORRECTION=(nnz40,max18,l1_232)")
    print("ACTUAL_Q_GE_1_SEMANTIC_STABILITY=True")
    print("ACTUAL_SAME_OBJECT_DROC=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
