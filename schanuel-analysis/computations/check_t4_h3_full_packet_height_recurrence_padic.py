"""Low-memory checks for the full-packet height/recurrence audit."""

from __future__ import annotations

from fractions import Fraction
from math import factorial, lgamma, log
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-FULL-PACKET-HEIGHT-RECURRENCE-PADIC-AUDIT.md"


def newest_simple_pole_coefficient(s: int, q: int) -> Fraction:
    product = 1
    for h in range(q):
        product *= (q - h) ** s
    return Fraction(1, product)


def exact_all_s_formula_checks() -> None:
    for s in range(2, 80):
        cumulative = 1
        for q in range(1, s):
            current = newest_simple_pole_coefficient(s, q)
            following = newest_simple_pole_coefficient(s, q + 1)
            assert following / current == Fraction(1, (q + 1) ** s)
            cumulative *= (q + 1) ** s
        assert cumulative == factorial(s) ** s


def asymptotic_scale_checks() -> None:
    # log((s!)^s)/s^2 = log(s)-1+o(1), so it is not o(s^2).
    previous = 0.0
    for s in (32, 64, 128, 256, 512, 1024):
        normalized = s * lgamma(s + 1) / (s * s)
        assert normalized > previous
        assert abs(normalized - (log(s) - 1)) < 4 * log(s) / s
        previous = normalized
    print("normalized log((s!)^s):", normalized)


def fixed_prime_support_counterexample() -> None:
    # The support is always {2,3}, while the Bezout modulus has A bits up to
    # constants.  This checks only the elementary obstruction used in Sec. 5.
    for exponent in range(1, 80):
        left = 2**exponent
        modulus = 3**exponent
        inverse = pow(left, -1, modulus)
        assert (left * inverse) % modulus == 1
        centered = min(inverse, modulus - inverse)
        assert centered * left >= modulus - 1


def report_checks() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "ADJACENT_TRANSFER_TOP_COEFFICIENT:                  ONE_OVER_QPLUS1_TO_S",
        "SEPARATELY_CLEARED_FULL_TRANSITIONS_HEIGHT_O_S2:    FALSE",
        "KAWASHIMA_PUBLISHED_DENOMINATOR_BOUND_O_S2:         FALSE_IN_GROWING_RANK",
        "PRIME_ADAPTIVE_SHORT_LOCAL_BEZOUT:                  OPEN",
        "LOG_HEIGHT_LITTLE_O_S2:                             NOT_PROVED",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    exact_all_s_formula_checks()
    asymptotic_scale_checks()
    fixed_prime_support_counterexample()
    report_checks()
    print("PASS: full-packet height recurrence/p-adic audit")


if __name__ == "__main__":
    main()
