"""Exponent and report checks for the short graded-content supplier audit."""

from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SHORT-GRADED-CONTENT-LITERATURE-SUPPLIER-AUDIT.md"


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")

    # Active powers: A=N^a, B=N^b, T=N^t, coefficient count n=N^(a+b).
    a = Fraction(6, 5)
    b = Fraction(3, 5)
    t = Fraction(27, 20)
    source_dimension = a + b
    required = Fraction(1, 1)

    # A literal jet entry has log size O(T log(T+B)), hence power t.
    log_entry = t
    # Hadamard for a T-row minor charges T times the logarithmic entry size.
    generic_minor = t + log_entry
    # Classical homogeneous Siegel: T/(AB) times the row-height charge.
    homogeneous_one_vector = t + log_entry - source_dimension

    assert source_dimension == Fraction(9, 5)
    assert generic_minor == Fraction(27, 10)
    assert homogeneous_one_vector == Fraction(9, 10)
    assert homogeneous_one_vector < required

    ordinary_falling_factorial = a
    structured_cardinal_hermite = t
    assert ordinary_falling_factorial == Fraction(6, 5) > required
    assert structured_cardinal_hermite == Fraction(27, 20) > required
    assert generic_minor > structured_cardinal_hermite

    # Reverse Minkowski adds only a polylogarithmic factor.
    reverse_minkowski_overhead = Fraction(0, 1)
    quotient_norm_bound = required
    max_projected_slope_bound = required
    seed_bound = max(
        quotient_norm_bound,
        max_projected_slope_bound + reverse_minkowski_overhead,
    )
    assert seed_bound == required

    required_markers = (
        "BOST_KUNNEMANN_TYPES_THE_AFFINE_OBSTRUCTION:          YES",
        "REVERSE_MINKOWSKI_CLOSES_WITH_MAX_PROJECTED_SLOPE:    CONDITIONAL",
        "GENERAL_INHOMOGENEOUS_PROXIMITY_ACTIVE_EXPONENT:      27/10",
        "BOMBIERI_VAALER_MARKS_THE_PRIMITIVE_AFFINE_CLASS:     NO",
        "SHORT_GRADED_CONTENT_GENERATORS:                      OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
        "JetKernelMaximumProjectedSlope",
        "delta_s <=mu(L_s)<=d_s/(2 lambda_1(L_s^*))",
    )
    for marker in required_markers:
        assert marker in text, marker

    print("T4_SHORT_GRADED_CONTENT_LITERATURE_SUPPLIER=PASS")
    print(f"SOURCE_DIMENSION_POWER={source_dimension}")
    print(f"HOMOGENEOUS_SIEGEL_ONE_VECTOR_POWER={homogeneous_one_vector}")
    print(f"GENERIC_AFFINE_PROXIMITY_POWER={generic_minor}")
    print(f"STRUCTURED_COMMON_DENOMINATOR_POWER={structured_cardinal_hermite}")
    print("MAX_PROJECTED_SLOPE_BOUND=OPEN")
    print("RANK_ONE_QUOTIENT_NORM_BOUND=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
