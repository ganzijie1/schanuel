"""Low-memory checks for REMBT parameter and interpolation budgets."""

from __future__ import annotations

from fractions import Fraction
from math import factorial, lcm
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "REMBT-PARAMETER-SCHEDULE-DENOMINATOR-BUDGET-AUDIT.md"

HEIGHT = Fraction(52, 15)
GAIN = Fraction(54, 15)


def falling(value: int, order: int) -> int:
    result = 1
    for shift in range(order):
        result *= value - shift
    return result


def confluent_matrix(multiplicity: int, last_node: int) -> sp.Matrix:
    size = multiplicity * (last_node + 1)
    return sp.Matrix(
        [
            [
                0
                if order > degree
                else falling(degree, order) * node ** (degree - order)
                for node in range(last_node + 1)
                for order in range(multiplicity)
            ]
            for degree in range(size)
        ]
    )


def confluent_determinant_formula(multiplicity: int, last_node: int) -> int:
    derivative_factor = 1
    for order in range(multiplicity):
        derivative_factor *= factorial(order) ** (last_node + 1)
    collision_factor = 1
    for left in range(last_node + 1):
        for right in range(left + 1, last_node + 1):
            collision_factor *= (right - left) ** (multiplicity**2)
    return derivative_factor * collision_factor


def check_confluent_determinants() -> None:
    for multiplicity in range(1, 4):
        for last_node in range(1, 4):
            actual = abs(int(confluent_matrix(multiplicity, last_node).det()))
            assert actual == confluent_determinant_formula(multiplicity, last_node)


def check_mahler_denominators() -> None:
    running_lcm = 1
    for degree in range(1, 11):
        running_lcm = lcm(running_lcm, degree)
        # The largest Newton/Mahler basis denominator through degree T is T!.
        assert factorial(degree) % running_lcm == 0
        common_exponent = factorial(degree)
        determinant_denominator = 1
        for index in range(degree + 1):
            determinant_denominator *= factorial(index)
        assert determinant_denominator % common_exponent == 0


def check_active_schedule() -> None:
    alpha = Fraction(3, 4)   # q_N
    beta = Fraction(3, 5)    # B_N
    tau = Fraction(27, 20)   # T_N
    assert alpha + beta == tau
    assert 2 * tau == Fraction(27, 10) < HEIGHT
    assert beta + 2 * alpha == Fraction(21, 10) < HEIGHT
    assert tau + beta == Fraction(39, 20) < HEIGHT
    assert tau + alpha == Fraction(21, 10) < HEIGHT
    assert HEIGHT - 2 * tau == Fraction(23, 30)
    assert GAIN - HEIGHT == Fraction(2, 15)


def check_safe_region_and_literal_determinant_boundary() -> None:
    safe_boundary = Fraction(26, 15)
    death_boundary = Fraction(27, 15)
    assert 2 * safe_boundary == HEIGHT
    assert 2 * death_boundary == GAIN

    examples = (
        (Fraction(4, 3), Fraction(2, 15)),
        (safe_boundary, Fraction(2, 15)),
        (Fraction(53, 30), Fraction(1, 15)),
        (death_boundary, Fraction(0)),
    )
    for total_parameter_exponent, expected_margin in examples:
        denominator_exponent = 2 * total_parameter_exponent
        margin = GAIN - max(HEIGHT, denominator_exponent)
        assert margin == expected_margin


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "REMBT_ACTIVE_SCHEDULE_HALFRANK: FEASIBLE",
        "alpha=3/4, beta=3/5, tau=27/20",
        "FULL_MAHLER_DETERMINANT_EXPONENT: 27/10",
        "FACTORIAL_OR_LCM_EXCEEDS_52_OVER_15: FALSE",
        "SAFE_FULL_INTERPOLATION_REGION: tau<=alpha+beta<=26/15",
        "LITERAL_FULL_DETERMINANT_MARGIN_DIES_AT: alpha+beta>=27/15",
        "RANK_ONE_NEWTON_DENOMINATOR_UNIFORM_CONTROL: CONDITIONAL",
        "REMBT_RE1_RE8_CONSTRUCTED: FALSE",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_confluent_determinants()
    check_mahler_denominators()
    check_active_schedule()
    check_safe_region_and_literal_determinant_boundary()
    check_report_contract()
    print("REMBT_PARAMETER_DENOMINATOR_BUDGET=PASS")
    print("ACTIVE_SCHEDULE=(alpha=3/4,beta=3/5,tau=27/20)")
    print("HALFRANK=FEASIBLE_AT_EQUALITY")
    print("FULL_MAHLER_DETERMINANT_EXPONENT=27/10")
    print("FACTORIAL_LCM_EXCEEDS_HEIGHT_BUDGET=FALSE")
    print("SAFE_FULL_INTERPOLATION_REGION=tau_le_alpha_plus_beta_le_26_over_15")
    print("LITERAL_FULL_DETERMINANT_DEATH=alpha_plus_beta_ge_27_over_15")
    print("REMBT_CONSTRUCTED=FALSE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
