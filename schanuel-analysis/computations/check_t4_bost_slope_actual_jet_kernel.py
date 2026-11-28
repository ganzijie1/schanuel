"""Low-memory contract checks for the Bost slope/jet-kernel audit."""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-BOST-SLOPE-ACTUAL-JET-KERNEL-AUDIT.md"


def check_active_exponents() -> None:
    a = Fraction(6, 5)
    b = Fraction(3, 5)
    t = Fraction(27, 20)
    assert 2 * t - (a + b) == Fraction(9, 10) < 1
    assert 2 * t - 1 == Fraction(17, 10)


def check_average_does_not_control_last_minimum() -> None:
    # Orthogonal lengths 2^{-m},2^m have product one but unbounded maximum.
    for m in range(1, 20):
        first = Fraction(1, 2**m)
        last = Fraction(2**m, 1)
        assert first * last == 1
        assert last > m


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "BOST_FILTERED_SLOPE_APPLIES_TO_JET_FILTRATION:       TRUE",
        "BOST_CONTROLS_DEGREE_OF_E_OVER_F:                    TRUE",
        "BOST_RECOVERS_HOMOGENEOUS_HEIGHT_POWER:             9/10",
        "BOST_AVERAGE_SLOPE_IMPLIES_LAST_MINIMUM:             FALSE",
        "ORIGIN_JETS_SEPARATE_HN_QUOTIENTS_INSIDE_F:          FALSE",
        "LOW_HEIGHT_DUAL_SPLITTING_CONSTRUCTED:               FALSE",
        "ALL_QUOTIENT_SAME_MAP_EVALUATION_FAMILY:             OPEN",
        "ACTIVE_LAMBDA_D_LE_1_OVER_8CD:                       OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
        "ActualKernelAllQuotientBost",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_active_exponents()
    check_average_does_not_control_last_minimum()
    check_report_contract()
    print("T4_BOST_SLOPE_ACTUAL_JET_KERNEL=PASS")
    print("JET_FILTERED_AVERAGE_SLOPE=AVAILABLE")
    print("HOMOGENEOUS_HEIGHT_POWER=9/10")
    print("ALL_QUOTIENT_HN_DETECTION=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
