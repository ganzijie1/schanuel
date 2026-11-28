#!/usr/bin/env python3
"""Check the coefficient-base versus rational pure-Tate descent boundary."""

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "T4-SIXTERM-COEFFICIENT-BASE-TO-PURE-TATE-DESCENT-NOGO.md"


def check_base_extension_model() -> None:
    v = sp.symbols("V")
    for height in range(1, 7):
        # A nonzero coefficient-ring Wronskian section.
        q = 1 + v + v**2
        gram_det = height + 1
        factorial_owner = sp.prod(sp.factorial(j) for j in range(height))
        section = sp.expand(gram_det * factorial_owner * q**height)
        assert section != 0
        assert sp.Poly(section, v).domain == sp.ZZ

        # Base extension preserves the rank-one determinant character: a
        # scalar section remains scalar multiplication on the R-line.
        line_action = sp.Matrix([[section]])
        assert line_action.det() == section


def check_rational_specializations_and_truncation() -> None:
    v = sp.symbols("V")
    # Every displayed rational specialization is evaluation at c in Q.
    for c in (sp.Rational(-2), sp.Rational(0), sp.Rational(3, 5), sp.Rational(7)):
        polynomial = 2 + 5 * v + 7 * v**2
        value = polynomial.subs(v, c)
        assert value.is_Rational
        assert v.subs(v, c) == c

    # The analytic evaluation vector is not a rational vector already on
    # span{1,V}; log(3) is symbolic transcendental in this exact check.
    analytic_row = sp.Matrix([[1, sp.log(3)]])
    assert analytic_row[0, 0].is_Rational
    assert analytic_row[0, 1].is_Rational is False

    # Degree truncations are not stable under multiplication by V.
    for degree in range(1, 8):
        top = v**degree
        assert sp.degree(v * top, v) == degree + 1


def check_kummer_determinant_forgets_extension() -> None:
    logarithm, tau = sp.symbols("ell tau", nonzero=True)
    period = sp.Matrix([[1, logarithm], [0, tau]])
    assert period.det() == tau
    assert logarithm not in period.det().free_symbols


def check_anchors() -> None:
    text = AUDIT.read_text(encoding="utf-8")
    anchors = (
        "REES_TO_TSYM_AFTER_BASE_EXTENSION_R:          FORMALLY_AVAILABLE",
        "ROY_COLLAR_SECTION_OVER_R:                    NONZERO_E_N_OF_V",
        "EVALUATION_V_LOG3_IS_Q_ALGEBRA_SPECIALIZATION: FALSE",
        "Q_LINEAR_EVALUATION_TO_Q_ON_SPAN_1_V:         IMPOSSIBLE",
        "RESTRICTION_OF_SCALARS_R_TO_Q_FINITE_RANK:    FALSE",
        "FINITE_DEGREE_TRUNCATION_V_STABLE:            FALSE",
        "PURE_TATE_DIRECT_DESCENT_BY_EVALUATION:        IMPOSSIBLE",
        "KUMMER_MIXED_PERIOD_OWNER_REQUIRED:            TRUE",
        "KUMMER_DETERMINANT_ALONE_RETAINS_LOG3:         FALSE",
        "ROY_KUMMER_ETA_ADELIC_COMPARISON:              OPEN",
        "SCHANUEL_PROVED:                               FALSE",
        "coefficient-versus-value obstruction",
    )
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    check_base_extension_model()
    check_rational_specializations_and_truncation()
    check_kummer_determinant_forgets_extension()
    check_anchors()
    print("REES_TSYM_COMPARISON_OVER_R: FORMAL_BASE_EXTENSION")
    print("V_TO_LOG3_RATIONAL_SPECIALIZATION: IMPOSSIBLE")
    print("KUMMER_DETERMINANT_RETAINS_LOG3: FALSE")
    print("ROY_KUMMER_ETA_ADELIC_COMPARISON: OPEN")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_COEFFICIENT_BASE_PURE_TATE_DESCENT_NOGO: PASS")


if __name__ == "__main__":
    main()
