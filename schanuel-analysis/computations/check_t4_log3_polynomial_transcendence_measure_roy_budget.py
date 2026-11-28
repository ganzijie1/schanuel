#!/usr/bin/env python3
"""Checks the log(3) polynomial transcendence-measure Roy budget audit."""

from fractions import Fraction
from pathlib import Path


def check_exponents() -> None:
    degree = Fraction(6, 5)
    log_height = Fraction(1, 1)
    wronskian_rank = Fraction(3, 5)
    roy = Fraction(27, 20)

    # In D^2(log B + D log D)/(1+log D), D log D dominates log B.
    assert degree > log_height
    measure = 3 * degree
    assert measure == Fraction(18, 5)
    assert measure - roy == Fraction(9, 4)

    total_measure = wronskian_rank + measure
    total_roy = wronskian_rank + roy
    assert total_measure == Fraction(21, 5)
    assert total_roy == Fraction(39, 20)
    assert total_measure - total_roy == Fraction(9, 4)

    factorial_gram = 2 * wronskian_rank
    assert factorial_gram == Fraction(6, 5)
    assert factorial_gram < roy


def check_restricted_and_hypothetical_regimes() -> None:
    degree = Fraction(6, 5)
    log_height = Fraction(1, 1)

    # Feldman's restricted condition D < (log B)^(1/4) fails by exponent.
    assert degree > log_height / 4

    # If delta < 1, log B dominates D log D and the cost is 1+2 delta.
    # The strict Roy inequality requires delta < (27/20-1)/2 = 7/40.
    threshold = (Fraction(27, 20) - 1) / 2
    assert threshold == Fraction(7, 40)
    assert 1 + 2 * threshold == Fraction(27, 20)


def check_length_height_conversion() -> None:
    coefficients = [3, -5, 2, 4]
    degree = len(coefficients) - 1
    coefficient_height = max(abs(value) for value in coefficients)
    length = sum(abs(value) for value in coefficients)
    assert length <= (degree + 1) * coefficient_height


def check_document_contract() -> None:
    root = Path(__file__).resolve().parents[1]
    text = (
        root / "T4-LOG3-POLYNOMIAL-TRANSCENDENCE-MEASURE-ROY-BUDGET-AUDIT.md"
    ).read_text(encoding="utf-8")
    for anchor in [
        "BEST_VERIFIED_UNIFORM_FORM:       D^2(log B+D log D)/(1+log D)",
        "CONSTANT_FOR_LOG3:                EFFECTIVELY_COMPUTABLE_NOT_NUMERICALLY_PRINTED",
        "MEASURE_COST_EXPONENT:            18/5",
        "WRONSKIAN_MEASURE_COST_EXPONENT:  21/5",
        "DIRECT_TRANSCENDENCE_MEASURE_FITS: FALSE",
        "SCHANUEL_PROVED:                  FALSE",
    ]:
        assert anchor in text


def main() -> None:
    check_exponents()
    check_restricted_and_hypothetical_regimes()
    check_length_height_conversion()
    check_document_contract()
    print("T4_LOG3_POLYNOMIAL_TRANSCENDENCE_MEASURE_ROY_BUDGET: PASS")
    print("BEST_VERIFIED_COST_EXPONENT: 18/5")
    print("ROY_PER_FACTOR_EXPONENT: 27/20")
    print("WRONSKIAN_COST_VS_NEGATIVE: 21/5 > 39/20")
    print("DIRECT_TRANSCENDENCE_MEASURE_FITS: FALSE")


if __name__ == "__main__":
    main()
