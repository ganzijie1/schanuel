#!/usr/bin/env python3
"""Checks the two-period measure / period-cell observability audit."""

from cmath import exp, log, pi
from fractions import Fraction
from pathlib import Path


def check_power_ledger() -> None:
    t0 = Fraction(6, 5)  # Z degree A
    t1 = Fraction(3, 5)  # W degree B and cyclotomic degree
    height = Fraction(1, 1)
    u = Fraction(27, 20)

    fixed_degree = t0
    fixed_measure = 3 * fixed_degree
    assert fixed_measure == Fraction(18, 5)
    assert fixed_measure - u == Fraction(9, 4)

    norm_degree = t0 + t1
    norm_log_height = height + t1
    assert norm_degree == Fraction(9, 5)
    assert norm_log_height == Fraction(8, 5)
    assert norm_degree > norm_log_height

    optimistic_norm_measure = 3 * norm_degree
    assert optimistic_norm_measure == Fraction(27, 5)
    assert optimistic_norm_measure - u == Fraction(81, 20)
    assert u < fixed_measure < optimistic_norm_measure


def check_rational_angle_one_log_identity() -> None:
    # Numerical regression for exp(L+2*pi*i*(a/M+ell))=3*zeta_M^a.
    M, a, ell = 11, 4, -7
    zeta = exp(2j * pi / M)
    x = log(3) + 2j * pi * (a / M + ell)
    assert abs(exp(x) - 3 * zeta**a) < 1e-12

    # P(X,W)=2 X^2 W-3 X+5 W^2 gives q(X)=P(X,3*zeta^a).
    w = 3 * zeta**a
    direct = 2 * x**2 * w - 3 * x + 5 * w**2
    q_coefficients = (5 * w**2, -3, 2 * w)
    specialized = sum(coefficient * x**degree for degree, coefficient in enumerate(q_coefficients))
    assert abs(direct - specialized) < 1e-14 * max(1, abs(direct))


def check_logical_boundary() -> None:
    # exp(log 3) and exp(2*pi*i) are algebraic; Schanuel n=2 therefore asks
    # for trdeg Q(log 3,2*pi*i)=2.  The executable checks the exact inputs.
    L = log(3)
    tau = 2j * pi
    assert abs(exp(L) - 3) < 1e-14
    assert abs(exp(tau) - 1) < 1e-14
    assert L.real != 0 and abs(L.imag) < 1e-15
    assert abs(tau.real) < 1e-15 and tau.imag != 0


def check_document_contract() -> None:
    root = Path(__file__).resolve().parents[1]
    text = (
        root / "T4-TWO-PERIOD-TRANSCENDENCE-MEASURE-OBSERVABILITY-AUDIT.md"
    ).read_text(encoding="utf-8")
    for anchor in [
        "BAKER_WUSTHOLZ_SCOPE:                         LINEAR_FORMS_ONLY",
        "ROY_WALDSCHMIDT_QUADRATIC_SCOPE:              HOMOGENEOUS_QUALITATIVE",
        "ARBITRARY_TWO_PERIOD_NONVANISHING_KNOWN:      FALSE",
        "RATIONAL_ANGLE_SAMPLE_IS_ONE_LOG_VALUE:       TRUE",
        "FIXED_LOG3_MEASURE_COST_EXPONENT:              18/5",
        "OPTIMISTIC_CYCLOTOMIC_NORM_COST_EXPONENT:      27/5",
        "ARITHMETIC_PERIOD_CELL_OBSERVABILITY_PROVED:   FALSE",
        "SCHANUEL_PROVED:                               FALSE",
    ]:
        assert anchor in text, anchor


def main() -> None:
    check_power_ledger()
    check_rational_angle_one_log_identity()
    check_logical_boundary()
    check_document_contract()
    print("T4_TWO_PERIOD_TRANSCENDENCE_MEASURE_OBSERVABILITY: PASS")
    print("FIXED_LOG3_COST_VS_ROY: 18/5 > 27/20")
    print("OPTIMISTIC_CYCLOTOMIC_NORM_COST_VS_ROY: 27/5 > 27/20")
    print("ARITHMETIC_PERIOD_CELL_OBSERVABILITY_PROVED: FALSE")


if __name__ == "__main__":
    main()
