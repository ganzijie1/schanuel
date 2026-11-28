"""Resource checks for cross-object submacroscopic contact determinants."""

from __future__ import annotations

from fractions import Fraction
from math import atanh, factorial, log, prod
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-CROSS-OBJECT-SUBMACROSCOPIC-DETERMINANT-AUDIT.md"


def gap(c: float) -> float:
    return c * atanh(c) + 0.5 * log(1.0 - c * c)


def falling(value: int, order: int) -> int:
    return prod(range(value - order + 1, value + 1)) if order else 1


def determinant(matrix: list[list[int]]) -> int:
    if len(matrix) == 1:
        return matrix[0][0]
    return sum(
        (-1) ** column
        * matrix[0][column]
        * determinant([row[:column] + row[column + 1 :] for row in matrix[1:]])
        for column in range(len(matrix))
    )


def check_wronskian_order() -> None:
    for exponents in ([5, 7], [5, 8, 12], [6, 9, 13, 18], [8, 11, 15, 20, 26]):
        rank = len(exponents)
        staircase = rank * (rank - 1) // 2
        leading_matrix = [
            [falling(exponent, derivative) for exponent in exponents]
            for derivative in range(rank)
        ]
        coefficient = determinant(leading_matrix)
        vandermonde = prod(
            exponents[j] - exponents[i]
            for i in range(rank)
            for j in range(i + 1, rank)
        )
        assert coefficient == vandermonde != 0
        assert sum(exponents) - staircase > 0


def check_cauchy_resource_bound() -> None:
    cases = (
        ((100, 8), (180, 9), (240, 12)),
        ((81, 3), (256, 8), (625, 20), (1296, 36)),
        ((1000, 10), (3000, 30), (9000, 45)),
    )
    for case in cases:
        total_dimension = sum(dimension for dimension, _contact in case)
        total_contact = sum(contact for _dimension, contact in case)
        local_energy = sum(
            Fraction(contact * contact, dimension) for dimension, contact in case
        )
        aggregate_energy = Fraction(total_contact * total_contact, total_dimension)
        assert local_energy >= aggregate_energy
        assert Fraction(total_contact, total_dimension) <= max(
            Fraction(contact, dimension) for dimension, contact in case
        )


def check_parameter_window() -> None:
    print("t rank Q_total contact capacity wronskian_tax expanded_dim")
    for t in (4, 8, 16, 32, 64):
        rank = t
        local_dimension = t**4
        local_contact = t**3
        total_dimension = rank * local_dimension
        total_contact = rank * local_contact
        capacity = rank * local_dimension * gap(1 / t)
        staircase = rank * (rank - 1) // 2
        derivative_overhead = staircase * log(t**5)
        axis = 1 + rank * (t * t - 1)
        expanded_dimension = axis * axis

        assert total_contact == t**4
        assert total_dimension == t**5
        assert capacity / total_contact < 1 / t
        assert staircase / total_contact < 1 / t
        assert derivative_overhead / total_contact < 0.5
        assert Fraction(total_contact, total_dimension) == Fraction(1, t)
        assert Fraction(total_contact, expanded_dimension) < Fraction(2, t * t)
        print(
            t,
            rank,
            total_dimension,
            total_contact,
            f"{capacity:.6g}",
            staircase,
            expanded_dimension,
        )


def check_hadamard_ledger() -> None:
    # log ||W||_1 <= sum h_j + R log Lambda + log(L!).
    for rank in range(2, 20):
        staircase = rank * (rank - 1) // 2
        local_log_heights = [Fraction(j + 1, rank) for j in range(rank)]
        derivative_log_norm = Fraction(7, 3)
        upper = (
            sum(local_log_heights, Fraction())
            + staircase * derivative_log_norm
            + Fraction(log(factorial(rank)))
        )
        assert upper > sum(local_log_heights, Fraction())


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "WRONSKIAN_CONTACT_LAW:                            SUM_N_MINUS_L_CHOOSE_2",
        "WRONSKIAN_HEIGHT_LAW:                             SUM_HEIGHT_PLUS_HADAMARD_TAX",
        "CAUCHY_SCHWARZ_HEIGHT_MULTIPLICITY_WINDOW:         EXISTS_ABSTRACTLY",
        "STANDARD_DIMENSION_CHARGING_ZERO_ESTIMATE:         INSUFFICIENT",
        "UNIVERSAL_RANK_ONLY_ZERO_ESTIMATE:                  FALSE_MONOMIAL_COUNTEREXAMPLE",
        "DETERMINANT_NATIVE_LOW_EFFECTIVE_DIMENSION_GATE:   OPEN",
        "INTEGRAL_INDEPENDENT_APPROXIMANT_FAMILY:           OPEN",
        "SCHANUEL_PROVED:                                   FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_wronskian_order()
    check_cauchy_resource_bound()
    check_parameter_window()
    check_hadamard_ledger()
    check_report_contract()
    print("T4_H3_CROSS_OBJECT_SUBMACROSCOPIC_DETERMINANT_CHECK=PASS")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
