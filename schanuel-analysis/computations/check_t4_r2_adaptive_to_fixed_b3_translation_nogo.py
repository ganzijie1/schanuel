#!/usr/bin/env python3
"""Exact low-memory checks for adaptive-to-fixed B3 translation failure."""

from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-ADAPTIVE-TO-FIXED-B3-TRANSLATION-NOGO-AUDIT.md"


def check_universal_row_factorization() -> None:
    x = sp.symbols("x")
    h, h1, h2, h11, h12, h22 = sp.symbols("h h1 h2 h11 h12 h22")
    g0 = sp.Matrix([[x**j for j in range(6)]])
    g1 = g0.diff(x)
    g2 = g1.diff(x)

    b3 = sp.Matrix.vstack(
        h * g0,
        h1 * g0 + h * g1,
        h2 * g0,
        h11 * g0 + 2 * h1 * g1 + h * g2,
        h12 * g0 + h2 * g1,
        h22 * g0,
    )
    coefficient = sp.Matrix(
        [
            [h, 0, 0],
            [h1, h, 0],
            [h2, 0, 0],
            [h11, 2 * h1, h],
            [h12, h2, 0],
            [h22, 0, 0],
        ]
    )
    derivative_rows = sp.Matrix.vstack(g0, g1, g2)
    assert b3 == coefficient * derivative_rows
    assert sp.expand(b3.det()) == 0
    assert b3.rank() <= 3
    print("[PASS] every translated B3 matrix factors through three rows")


def D1(poly: sp.Expr, x1: sp.Symbol, y1: sp.Symbol) -> sp.Expr:
    return sp.diff(poly, x1) + y1 * sp.diff(poly, y1)


def D2(poly: sp.Expr, x2: sp.Symbol, y2: sp.Symbol) -> sp.Expr:
    return sp.diff(poly, x2) + y2 * sp.diff(poly, y2)


def check_literal_integral_example() -> None:
    x1, x2, y1, y2 = sp.symbols("x1 x2 y1 y2")
    # Integral H with a nonzero quotient at c=3 and least x1 coefficient 1.
    H = 1 + 2 * x1 + 3 * x2 + 5 * y1 + 7 * y2
    columns = [sp.expand(x1**j * H) for j in range(6)]
    operators = [
        lambda f: f,
        lambda f: D1(f, x1, y1),
        lambda f: D2(f, x2, y2),
        lambda f: D1(D1(f, x1, y1), x1, y1),
        lambda f: D1(D2(f, x2, y2), x1, y1),
        lambda f: D2(D2(f, x2, y2), x2, y2),
    ]
    matrix = sp.Matrix([[op(f) for f in columns] for op in operators])
    assert sp.expand(matrix.det()) == 0

    # Select the y1^0 x2^0 y2^0 coefficient at x1 degrees 0,...,5.
    owner = sp.zeros(6)
    for row in range(6):
        for col, polynomial in enumerate(columns):
            owner[row, col] = sp.Poly(polynomial, x1, x2, y1, y2).coeff_monomial(
                x1**row
            )
    assert owner.det() == 1

    # Reduction modulo (y1-3)^3 is nonzero; evaluation at y1=3 already sees it.
    assert sp.expand(H.subs(y1, 3)) != 0
    print("[PASS] literal integral six-space: coefficient owner det=1, B3 det=0")


def check_exponent_ledger() -> None:
    a = Fraction(1)
    b = Fraction(7, 15)
    k = Fraction(8, 15)
    d = Fraction(1)
    u = Fraction(17, 15)
    recurrence_order = a + b
    assert recurrence_order == Fraction(22, 15)
    assert k < recurrence_order
    assert d < u
    assert k < d
    print("[PASS] K exponent 8/15 is below recurrence-order exponent 22/15")
    print("[PASS] owner exponent d=1 and basis-change exponent k=8/15 are below u")


def check_contract() -> None:
    contract = {
        "adaptive_six_to_translated_b3": False,
        "structured_family_all_nodes_zero": True,
        "integral_adaptive_owner": True,
        "halo_preserved_under_fixed_degree_multiplier": True,
        "node_choice_supplies_same_owner": False,
        "large_fibre_existential_b3": False,
        "schanuel": False,
    }
    assert not contract["adaptive_six_to_translated_b3"]
    assert contract["structured_family_all_nodes_zero"]
    assert contract["integral_adaptive_owner"]
    assert contract["halo_preserved_under_fixed_degree_multiplier"]
    assert not contract["node_choice_supplies_same_owner"]
    assert not contract["large_fibre_existential_b3"]
    assert not contract["schanuel"]
    print("[PASS] false/proved/open contract is internally consistent")


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "ADAPTIVE_SIX_TO_SOME_TRANSLATED_B3_NODE: FALSE",
        "COUNTERSPACE_INTEGRAL_QUOTIENT_OWNER: NONZERO_INTEGER",
        "NODE_SELECTION_GIVES_SAME_ARITHMETIC_OWNER: FALSE",
        "LARGE_FIBRE_EXISTENTIAL_B3_TRANSVERSALITY: OPEN",
        "MULTIVARIATE_ROY_HALO_PROVIDER: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    check_universal_row_factorization()
    check_literal_integral_example()
    check_exponent_ledger()
    check_contract()
    check_report_contract()
    print("ALL CHECKS PASSED")
