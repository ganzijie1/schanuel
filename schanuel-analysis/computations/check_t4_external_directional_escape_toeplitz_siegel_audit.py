"""Consistency checks for the external directional-escape supplier audit."""

from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-EXTERNAL-DIRECTIONAL-ESCAPE-TOEPLITZ-SIEGEL-AUDIT.md"


def check_active_exponents() -> None:
    m = Fraction(6, 5)
    width = Fraction(11, 20)
    rows = Fraction(27, 20)
    log_covol = Fraction(27, 10)

    rank = m + width
    forney_degree = rows - m
    mean_log_height = log_covol - rank
    canonical_univariate_bezout = forney_degree + rows

    assert rank == Fraction(7, 4)
    assert forney_degree == Fraction(3, 20)
    assert mean_log_height == Fraction(19, 20)
    assert canonical_univariate_bezout == Fraction(3, 2)
    assert mean_log_height < 1
    assert log_covol > 1
    assert canonical_univariate_bezout > 1


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "FUKSHANSKY_AVOIDANCE_TOUCHES_DIRECTIONAL_NONVANISHING: YES",
        "GENERAL_AVOIDANCE_HEIGHT_USES_FULL_SUBSPACE_HEIGHT:     YES",
        "GENERAL_AVOIDANCE_ACTIVE_LOG_HEIGHT_IS_oN:              NO",
        "AVOIDANCE_FULL_HEIGHT_DEPENDENCE_IS_SHARP:              YES",
        "INHOMOGENEOUS_MINOR_BOUND_TOUCHES_AFFINE_ESCAPE:        YES",
        "INHOMOGENEOUS_ACTIVE_MINOR_BOUND_IS_oN:                 NO",
        "FORNEY_THEORY_SUPPLIES_DEGREE_AND_RANK:                 YES",
        "FORNEY_THEORY_SUPPLIES_INTEGER_COEFFICIENT_HEIGHT:      NO",
        "FIXED_SYMBOL_TOEPLITZ_STABILITY_ASSUMPTIONS_HOLD:       NO",
        "ARITHMETIC_NULLSTELLENSATZ_RETURNS_UNIT_IDENTITY:       NO",
        "CANONICAL_UNIVARIATE_BEZOUT_ACTIVE_LOG_HEIGHT_IS_oN:    NO",
        "DIRECT_EXTERNAL_RHO_OBS_SUPPLIER:                       NOT_FOUND",
        "CONDITIONAL_ARITHMETIC_UNIMODULAR_COMPLETION_ROUTE:     OPEN",
        "SCHANUEL_PROVED:                                        FALSE",
    )
    for marker in markers:
        assert marker in text, marker

    required_sources = (
        "math/0409375",
        "0808.2476",
        "2308.05827",
        "10.1016/0012-365X(86)90138-X",
        "10.1137/0313029",
        "cs/0505030",
        "2608.24151",
        "math/9911094",
    )
    for source in required_sources:
        assert source in text, source


def main() -> None:
    check_active_exponents()
    require_markers()
    print("PASS: external supplier classifications and active exponents are consistent")


if __name__ == "__main__":
    main()
