"""Exact small checks for the power-of-two 2-adic residue lift."""

from __future__ import annotations

from math import factorial
from pathlib import Path

from check_t4_h3_all_s_primitive_content_residue import (
    endpoint_denominator,
    jet_matrix,
    residue_coefficients,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-P2-MULTILEVEL-RESIDUE-LIFT-AUDIT.md"


def valuation_two(value: int) -> int:
    value = abs(value)
    result = 0
    while value and value % 2 == 0:
        result += 1
        value //= 2
    return result


def k_two(width: int, order: int) -> int:
    level = width.bit_length() - 1
    return min(
        level * tail - valuation_two(factorial(tail))
        for tail in range(width, order)
    )


def largest_smith_two(width: int, order: int) -> int:
    smith = jet_matrix(width, order).snf()
    return max(
        valuation_two(int(smith[index, index])) for index in range(order)
    )


def check_one_centre_false_negatives() -> None:
    # These matrices are at most 35 by 64; no large Smith computation occurs.
    expected = {
        (3, 7): (2, 1),
        (5, 17): (8, 7),
        (8, 35): (18, 17),
    }
    for (width, order), (smith_expected, k_expected) in expected.items():
        smith = largest_smith_two(width, order)
        k_value = k_two(width, order)
        denominator = endpoint_denominator(width, order)
        assert (smith, k_value) == (smith_expected, k_expected)
        assert smith > k_value
        assert valuation_two(denominator) == 0


def check_exact_residue_integrality() -> None:
    for width in (2, 4, 8, 16):
        minimum = min(
            valuation_two(coefficient.numerator)
            - valuation_two(coefficient.denominator)
            for polynomial in residue_coefficients(width)
            for coefficient in polynomial
        )
        assert minimum == 0


def check_symbolic_valuation_majorant() -> None:
    # This is the scalar inequality (3.3), independent of rational matrices.
    for exponent in range(1, 11):
        width = 1 << exponent
        factorial_valuations = [0] * (width + 1)
        for value in range(1, width + 1):
            factorial_valuations[value] = (
                factorial_valuations[value - 1] + valuation_two(value)
            )
        width_factorial_valuation = factorial_valuations[width]
        for node in range(width):
            binomial_valuation = (
                factorial_valuations[width - 1]
                - factorial_valuations[node]
                - factorial_valuations[width - 1 - node]
            )
            assert binomial_valuation == 0
            for degree in range(width):
                ell = width - 1 - degree
                scalar_valuation = (
                    width * width_factorial_valuation
                    - factorial_valuations[degree]
                    - valuation_two(width - node)
                    - width
                    * (
                        factorial_valuations[node]
                        + factorial_valuations[width - 1 - node]
                    )
                )
                assert scalar_valuation == (
                    exponent * width
                    - valuation_two(width - node)
                    - factorial_valuations[degree]
                )
                assert scalar_valuation - exponent * ell >= 0


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "ONE_CENTRE_E2_LE_K2_ENDPOINT_CRITERION_NECESSARY:    FALSE",
        "FIRST_ONE_CENTRE_FALSE_NEGATIVE_S3_N7:               PROVED",
        "POWER_OF_TWO_FULL_ORDER_P2_INTEGRAL_RESIDUES:        PROVED",
        "POWER_OF_TWO_ENDPOINT_MULTIPLIER_EXACTLY_ONE:        PROVED",
        "POWER_OF_TWO_P2_NONOBSTRUCTION_THROUGH_S_SQUARED:    PROVED",
        "P2_INFINITE_QUADRATIC_LOCAL_SUBSEQUENCE:             PROVED",
        "UNIFORM_ALL_S_QUADRATIC_P2_NONOBSTRUCTION:            OPEN",
        "GLOBAL_PRIMITIVE_QUADRATIC_SUBSEQUENCE:               OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    require_markers()
    check_one_centre_false_negatives()
    check_exact_residue_integrality()
    check_symbolic_valuation_majorant()
    print("PASS: power-of-two full-order endpoint lift is 2-integral with multiplier one")


if __name__ == "__main__":
    main()
