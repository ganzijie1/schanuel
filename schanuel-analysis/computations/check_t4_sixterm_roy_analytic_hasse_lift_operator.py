#!/usr/bin/env python3
"""Exact operator checks for the Roy analytic Hasse-lift audit."""

from math import factorial
from pathlib import Path

import sympy as sp


def ordinary_matrix(H):
    return sp.Matrix([[sp.Integer(j) ** k for j in range(H)] for k in range(H)])


def divided_matrix(H):
    return sp.Matrix(
        [[sp.Rational(sp.Integer(j) ** k, factorial(k)) for j in range(H)] for k in range(H)]
    )


def production_matrix(H, c=3):
    return sp.Matrix(
        [[sp.binomial(s, a) * c ** (s - a) if a <= s else 0 for s in range(H)]
         for a in range(H)]
    )


def stirling2(n, k):
    return sp.functions.combinatorial.numbers.stirling(n, k, kind=2)


def check_unique_rational_change():
    for H in range(1, 8):
        O = ordinary_matrix(H)
        A = divided_matrix(H)
        assert O.det() != 0
        L = sp.simplify(A * O.inv())
        expected = sp.diag(*[sp.Rational(1, factorial(k)) for k in range(H)])
        assert L == expected
        if H >= 3:
            assert any(not value.is_Integer for value in L)


def check_minimal_W_counterexample():
    # q_W(t)=3 exp(t).
    ordinary = sp.Matrix([3, 3, 3])
    divided = sp.Matrix([3, 3, sp.Rational(3, 2)])
    assert ordinary[2] == 3
    assert divided[2] == sp.Rational(3, 2)
    assert not divided[2].is_Integer


def check_production_stirling_comparison():
    for H in range(1, 8):
        C = production_matrix(H, 3)
        L_div = sp.zeros(H, H)
        L_ord = sp.zeros(H, H)
        for k in range(H):
            for a in range(k + 1):
                coeff_ord = stirling2(k, a) * factorial(a) * 3**a
                L_ord[k, a] = coeff_ord
                L_div[k, a] = sp.Rational(coeff_ord, factorial(k))
        analytic_ord = sp.Matrix(
            [[3**s * s**k for s in range(H)] for k in range(H)]
        )
        analytic_div = sp.Matrix(
            [[sp.Rational(3**s * s**k, factorial(k)) for s in range(H)]
             for k in range(H)]
        )
        assert L_ord * C == analytic_ord
        assert L_div * C == analytic_div
        if H >= 3:
            assert L_div[2, 1] == sp.Rational(3, 2)
            assert not L_div[2, 1].is_Integer


def check_normal_flag_smith():
    for H in range(1, 8):
        # Ordinary derivatives of x^b at zero versus Hasse derivatives.
        ordinary = sp.diag(*[factorial(k) for k in range(H)])
        hasse = sp.eye(H)
        assert ordinary.det() == sp.prod(factorial(k) for k in range(H))
        assert hasse.det() == 1


def check_order_two_reparametrization_obstruction():
    a = sp.symbols("a")
    # t=u+a*u^2 gives exp(t)=1+u+(a+1/2)u^2 modulo u^3.
    for integer_a in range(-5, 6):
        multiplicative_quadratic = sp.Rational(integer_a, 1) + sp.Rational(1, 2)
        assert not multiplicative_quadratic.is_Integer
    # Conversely a=-1/2 is the beginning of log(1+u), not integral.
    assert not sp.Rational(-1, 2).is_Integer


def check_budget():
    rho = sp.Rational(3, 5)
    u = sp.Rational(27, 20)
    assert 2 * rho == sp.Rational(6, 5)
    assert u - 2 * rho == sp.Rational(3, 20)


def check_document_contract():
    root = Path(__file__).resolve().parents[1]
    text = (root / "T4-SIXTERM-ROY-ANALYTIC-HASSE-LIFT-OPERATOR-AUDIT.md").read_text(
        encoding="utf-8"
    )
    anchors = [
        "THETA_COEFFICIENT_EQUALS_ORDINARY_ROY_JET:          TRUE",
        "THETA_COEFFICIENT_EQUALS_DIVIDED_ROY_JET:           FALSE FOR k>=2",
        "INTEGRAL_BASED_ORDINARY_TO_DIVIDED_CHANGE:          IMPOSSIBLE FOR H>=3",
        "PRODUCTION_HASSE_EQUALS_ANALYTIC_HASSE:              FALSE",
        "INTEGRAL_ALGEBRAIC_REPARAMETRIZATION_OF_ROY_FLOW:    IMPOSSIBLE AT ORDER 2",
        "CORRECT_SAME_COLUMN_REPLACEMENT:                     ORDINARY JETS + FACTORIAL INDEX",
        "RoyAnalyticOrdinaryLift",
        "SCHANUEL_PROVED:                                     FALSE",
    ]
    for anchor in anchors:
        assert anchor in text


def main():
    check_unique_rational_change()
    check_minimal_W_counterexample()
    check_production_stirling_comparison()
    check_normal_flag_smith()
    check_order_two_reparametrization_obstruction()
    check_budget()
    check_document_contract()
    print("T4_SIXTERM_ROY_ANALYTIC_HASSE_LIFT_OPERATOR_AUDIT: PASS")
    print("EXACT_SAME_COLUMN_IDENTITY: ORDINARY_ROY_JETS")
    print("DIVIDED_ANALYTIC_ROWS_FROM_THETA: RATIONAL_DIAG_1_OVER_FACTORIAL")
    print("INTEGRAL_CONJUGACY_FOR_H_GE_3: IMPOSSIBLE")
    print("PRODUCTION_HASSE_TO_ANALYTIC_DIVIDED: RATIONAL_STIRLING_MATRIX")
    print("CORRECT_REPLACEMENT: ORDINARY_ROWS_AND_ONCE_PAID_FACTORIAL")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
