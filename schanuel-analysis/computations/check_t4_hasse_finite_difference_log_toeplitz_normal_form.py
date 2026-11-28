"""Exact checks for the finite-difference/log-Toeplitz Hasse normal form."""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import comb, factorial
from pathlib import Path

import sympy as sp
from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-HASSE-FINITE-DIFFERENCE-LOG-TOEPLITZ-NORMAL-FORM-AUDIT.md"


def valuation(value: int | Fraction | sp.Rational, prime: int) -> int:
    value = Fraction(value)

    def integer_valuation(number: int) -> int:
        number = abs(number)
        result = 0
        while number and number % prime == 0:
            result += 1
            number //= prime
        return result

    return integer_valuation(value.numerator) - integer_valuation(value.denominator)


def signed_stirling_first(n: int, k: int) -> int:
    if n == k == 0:
        return 1
    if n == 0 or k < 0 or k > n:
        return 0
    table = [[0] * (n + 1) for _ in range(n + 1)]
    table[0][0] = 1
    for row in range(1, n + 1):
        for column in range(1, row + 1):
            table[row][column] = (
                table[row - 1][column - 1]
                - (row - 1) * table[row - 1][column]
            )
    return table[n][k]


def hasse_matrix(node_count: int, q: int, rank: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                0 if i > n else comb(n, i) * a ** (n - i)
                for a in range(node_count)
                for i in range(q)
            ]
            for n in range(rank)
        ]
    )


def falling_row_change(rank: int) -> sp.Matrix:
    return sp.Matrix(
        [[signed_stirling_first(n, r) for r in range(rank)] for n in range(rank)]
    )


def node_difference_column_change(node_count: int, q: int) -> sp.Matrix:
    """Columns give new difference functionals in the old node-major basis."""
    columns: list[list[int]] = []
    for m in range(node_count):
        for i in range(q):
            column = [0] * (node_count * q)
            for a in range(m + 1):
                column[a * q + i] = (-1) ** (m - a) * comb(m, a)
            columns.append(column)
    return sp.Matrix(node_count * q, node_count * q, lambda r, c: columns[c][r])


def log_toeplitz_matrix(node_count: int, q: int, rank: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                sp.Rational(signed_stirling_first(n - m, i), factorial(n - m))
                if n >= m
                else 0
                for m in range(node_count)
                for i in range(q)
            ]
            for n in range(rank)
        ]
    )


def transformed_matrix(node_count: int, q: int, rank: int) -> sp.Matrix:
    return (
        falling_row_change(rank)
        * hasse_matrix(node_count, q, rank)
        * node_difference_column_change(node_count, q)
    )


def determinantal_valuation(matrix: sp.Matrix, prime: int) -> int:
    rank = matrix.rows
    best: int | None = None
    for selected in combinations(range(matrix.cols), rank):
        determinant = matrix[:, selected].det()
        if determinant:
            order = valuation(determinant, prime)
            best = order if best is None else min(best, order)
    assert best is not None
    return best


def integer_determinantal_valuation(matrix: sp.Matrix, prime: int) -> int:
    smith = fmpz_mat([[int(entry) for entry in row] for row in matrix.tolist()]).snf()
    return sum(valuation(int(smith[i, i]), prime) for i in range(matrix.rows))


def adjacent_exponent(node_count: int, q: int, degree: int, prime: int) -> int:
    upper = integer_determinantal_valuation(
        hasse_matrix(node_count, q, degree + 1), prime
    )
    lower = integer_determinantal_valuation(
        hasse_matrix(node_count, q, degree), prime
    )
    return upper - lower


def check_unimodular_changes_and_normal_form() -> None:
    x, z, t = sp.symbols("x z t")
    for node_count, q, rank in ((3, 4, 6), (4, 3, 7), (5, 2, 6)):
        row_change = falling_row_change(rank)
        column_change = node_difference_column_change(node_count, q)
        assert row_change.det() == 1
        assert column_change.det() == 1
        assert all(entry.q == 1 for entry in row_change.inv())
        assert all(entry.q == 1 for entry in column_change.inv())

        normalized = log_toeplitz_matrix(node_count, q, rank)
        diagonal = sp.diag(*(factorial(n) for n in range(rank)))
        assert transformed_matrix(node_count, q, rank) == diagonal * normalized

        for n in range(rank):
            for m in range(node_count):
                for i in range(q):
                    expected = normalized[n, m * q + i]
                    log_coefficient = sp.expand(sp.log(1 + z).series(z, 0, rank).removeO() ** i / factorial(i))
                    log_coefficient = sp.expand(z**m * log_coefficient).coeff(z, n)
                    assert sp.simplify(log_coefficient - expected) == 0
                    if n >= m:
                        binomial_polynomial = sp.prod(
                            t - j for j in range(n - m)
                        ) / sp.factorial(n - m)
                        assert sp.expand(binomial_polynomial).coeff(t, i) == expected
                    else:
                        assert expected == 0


def check_full_minor_factor_and_endpoint_cancellation() -> None:
    for node_count, q, degree, prime in (
        (3, 3, 4, 2),
        (4, 3, 5, 3),
        (3, 4, 6, 2),
    ):
        for rank in (degree, degree + 1):
            integral = transformed_matrix(node_count, q, rank)
            normalized = log_toeplitz_matrix(node_count, q, rank)
            integral_order = determinantal_valuation(integral, prime)
            normalized_order = determinantal_valuation(normalized, prime)
            row_factor = sum(valuation(factorial(n), prime) for n in range(rank))
            assert integral_order == row_factor + normalized_order

        original_gain = adjacent_exponent(node_count, q, degree, prime) - adjacent_exponent(
            node_count + 1, q, degree, prime
        )
        normalized_gain = (
            determinantal_valuation(
                log_toeplitz_matrix(node_count, q, degree + 1), prime
            )
            - determinantal_valuation(log_toeplitz_matrix(node_count, q, degree), prime)
            - determinantal_valuation(
                log_toeplitz_matrix(node_count + 1, q, degree + 1), prime
            )
            + determinantal_valuation(
                log_toeplitz_matrix(node_count + 1, q, degree), prime
            )
        )
        assert original_gain == normalized_gain


def check_high_jet_zero_range() -> None:
    z = sp.symbols("z")
    samples = ((2, 5, 4), (3, 4, 4), (4, 3, 4), (5, 4, 6))
    for node_count, q, degree in samples:
        assert node_count + q > degree + 1
        old = log_toeplitz_matrix(node_count, q, degree + 1)
        new_block = log_toeplitz_matrix(node_count + 1, q, degree + 1)[
            :, node_count * q : (node_count + 1) * q
        ]
        coefficients = sp.zeros(old.cols, q)
        for i in range(q):
            for j in range(i + 1, q):
                coefficients[(node_count - 1) * q + j, i] = comb(j, i)
        assert new_block == old * coefficients
        assert all(entry.q == 1 for entry in coefficients)

        for prime in (2, 3, 5):
            assert adjacent_exponent(node_count, q, degree, prime) == adjacent_exponent(
                node_count + 1, q, degree, prime
            )

    # At equality B+q-1=T, the first omitted term has order exactly T.
    node_count, q = 3, 4
    degree = node_count + q - 1
    old = log_toeplitz_matrix(node_count, q, degree + 1)
    new_column = log_toeplitz_matrix(node_count + 1, q, degree + 1)[:, node_count * q]
    proposed = sum(
        (comb(j, 0) * old[:, (node_count - 1) * q + j] for j in range(1, q)),
        sp.zeros(degree + 1, 1),
    )
    residual = new_column - proposed
    assert all(residual[n] == 0 for n in range(degree))
    assert residual[degree] == sp.Rational(1, factorial(q))


def check_critical_first_tail_formula() -> None:
    for node_count, q, prime in (
        (3, 4, 2),
        (4, 3, 3),
        (5, 4, 5),
        (6, 5, 2),
    ):
        degree = node_count + q - 1
        old_alpha = adjacent_exponent(node_count, q, degree, prime)
        augmented_alpha = adjacent_exponent(node_count + 1, q, degree, prime)
        residual_order = valuation(factorial(degree) // factorial(q), prime)
        assert augmented_alpha == min(old_alpha, residual_order)
        assert old_alpha - augmented_alpha == max(
            0, old_alpha - residual_order
        )


def check_half_rank_factorial_annihilator_counterexample() -> None:
    A, node_count, degree, prime = 3, 15, 30, 5
    q = A + 1
    assert q == 2 * ((degree + node_count - 1) // node_count)
    old_alpha = adjacent_exponent(node_count, q, degree, prime)
    augmented_alpha = adjacent_exponent(node_count + 1, q, degree, prime)
    gain = old_alpha - augmented_alpha
    assert (old_alpha, augmented_alpha, gain) == (5, 4, 1)
    assert valuation(factorial(A), prime) == 0


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "INTEGRAL_FALLING_FACTORIAL_ROW_CHANGE:              UNIMODULAR",
        "INTEGRAL_NODE_TO_DIFFERENCE_COLUMN_CHANGE:          UNIMODULAR",
        "HASSE_MATRIX_LOG_TOEPLITZ_NORMAL_FORM:               PROVED",
        "BINOMIAL_EGF_COEFFICIENT_FORM:                       PROVED",
        "COMMON_ROW_FACTOR_ENDPOINT_CANCELLATION:             PROVED",
        "HIGH_JET_ENDPOINT_ZERO_RANGE:                        PROVED",
        "CRITICAL_FIRST_TAIL_ENDPOINT_FORMULA:                PROVED",
        "HALF_RANK_FACTORIAL_ENDPOINT_ANNIHILATOR:             FALSE",
        "GENERAL_LOG_TOEPLITZ_DETERMINANTAL_DIVISORS:         OPEN",
        "SATURATED_LAYER_EXCHANGE_LOG_BOUND:                  OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_unimodular_changes_and_normal_form()
    check_full_minor_factor_and_endpoint_cancellation()
    check_high_jet_zero_range()
    check_critical_first_tail_formula()
    check_half_rank_factorial_annihilator_counterexample()
    check_report_contract()
    print("T4_HASSE_FINITE_DIFFERENCE_LOG_TOEPLITZ_NORMAL_FORM=PASS")
    print("HASSE_MATRIX_LOG_TOEPLITZ_NORMAL_FORM=PROVED")
    print("COMMON_ROW_FACTOR_ENDPOINT_CANCELLATION=PROVED")
    print("HIGH_JET_ENDPOINT_ZERO_RANGE=PROVED")
    print("CRITICAL_FIRST_TAIL_ENDPOINT_FORMULA=PROVED")
    print("HALF_RANK_FACTORIAL_ENDPOINT_ANNIHILATOR=FALSE")
    print("SATURATED_LAYER_EXCHANGE_LOG_BOUND=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
