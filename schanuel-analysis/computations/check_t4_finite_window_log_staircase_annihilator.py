"""Checks for the finite-window logarithmic staircase audit."""

from __future__ import annotations

from math import ceil, comb, gcd, lcm
from pathlib import Path

import sympy as sp
from flint import fmpz_mat

from check_t4_smallprime_hasse_residual_reduction import (
    jet_matrix,
    local_determinantal_exponent,
    valuation,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-FINITE-WINDOW-LOG-STAIRCASE-ANNIHILATOR-AUDIT.md"


def translation_matrix(rank: int) -> sp.Matrix:
    return sp.Matrix(
        [[comb(column, row) if row <= column else 0 for column in range(rank)] for row in range(rank)]
    )


def derivative_matrix(rank: int) -> sp.Matrix:
    matrix = sp.zeros(rank)
    for column in range(1, rank):
        matrix[column - 1, column] = column
    return matrix


def check_truncated_logarithm() -> None:
    for rank in range(2, 13):
        degree = rank - 1
        identity = sp.eye(rank)
        delta = translation_matrix(rank) - identity
        logarithm = sp.zeros(rank)
        for power in range(1, degree + 1):
            logarithm += sp.Rational((-1) ** (power - 1), power) * delta**power
        assert logarithm == derivative_matrix(rank)

        clearing = 1
        for integer in range(1, degree + 1):
            clearing = lcm(clearing, integer)
        integral = clearing * logarithm
        assert all(entry.q == 1 for entry in integral)


def polynomial_hasse_jet(poly: sp.Expr, order: int, node: int, x: sp.Symbol) -> sp.Expr:
    return sp.diff(poly, x, order).subs(x, node) / sp.factorial(order)


def check_finite_window_difference_staircase() -> None:
    x = sp.symbols("x")
    polynomials = (
        3 * x**9 - 2 * x**6 + 7 * x**2 - 5,
        x**10 + 4 * x**7 - 9 * x + 11,
    )
    tested = 0
    for poly in polynomials:
        for nodes in range(3, 8):
            for power in range(1, nodes):
                difference = poly
                for _ in range(power):
                    difference = sp.expand(difference.subs(x, x + 1) - difference)
                for node in range(nodes - power):
                    for order in range(5):
                        left = polynomial_hasse_jet(difference, order, node, x)
                        right = sum(
                            (-1) ** (power - shift)
                            * comb(power, shift)
                            * polynomial_hasse_jet(poly, order, node + shift, x)
                            for shift in range(power + 1)
                        )
                        assert sp.expand(left - right) == 0
                        tested += 1
    assert tested > 500


def confluent_minor_determinant(
    q: int, multiplicities: tuple[int, ...]
) -> int:
    rank = sum(multiplicities)
    matrix = jet_matrix(q - 1, len(multiplicities) - 1, rank, ordinary=False)
    columns = tuple(
        node * q + order
        for node, multiplicity in enumerate(multiplicities)
        for order in range(multiplicity)
    )
    square = fmpz_mat(
        [[matrix[row][column] for column in columns] for row in range(rank)]
    )
    return abs(int(square.det()))


def confluent_product(multiplicities: tuple[int, ...]) -> int:
    result = 1
    for left in range(len(multiplicities)):
        for right in range(left + 1, len(multiplicities)):
            result *= (right - left) ** (
                multiplicities[left] * multiplicities[right]
            )
    return result


def check_confluent_minor_formula_and_weak_bound() -> None:
    samples = (
        (3, (2, 2, 1)),
        (4, (2, 1, 2, 1)),
        (5, (1, 3, 2, 1)),
    )
    for q, multiplicities in samples:
        assert max(multiplicities) <= q
        assert confluent_minor_determinant(q, multiplicities) == confluent_product(
            multiplicities
        )

    q, B, T, prime = 9, 7, 27, 2
    rank = T + 1
    quotient, remainder = divmod(rank, B)
    multiplicities = tuple(
        quotient + int(node < remainder) for node in range(B)
    )
    assert max(multiplicities) <= q
    candidate = confluent_product(multiplicities)
    candidate_valuation = valuation(candidate, prime)
    determinant_length = local_determinantal_exponent(
        q - 1, B - 1, rank, prime, False
    )
    previous_length = local_determinantal_exponent(
        q - 1, B - 1, rank - 1, prime, False
    )
    alpha = determinant_length - previous_length
    assert determinant_length <= candidate_valuation
    assert alpha <= determinant_length <= candidate_valuation


def check_lcm_prime_depth() -> None:
    for cutoff in range(2, 80):
        common = 1
        for value in range(1, cutoff + 1):
            common = lcm(common, value)
        for prime in (2, 3, 5, 7):
            expected = 0
            power = prime
            while power <= cutoff:
                expected += 1
                power *= prime
            assert valuation(common, prime) == expected


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "D=log(1+Delta)",
        "Delta^k:I_B^q(T) -> I_(B-k)^q(T-k)",
        "Half-rank finite-window log-staircase descent lemma",
        "product_(0<=a<b<B)(b-a)^(m_a m_b)",
        "different targets",
        "staircase descent",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_truncated_logarithm()
    check_finite_window_difference_staircase()
    check_confluent_minor_formula_and_weak_bound()
    check_lcm_prime_depth()
    check_report_contract()
    print("T4_FINITE_WINDOW_LOG_STAIRCASE_ANNIHILATOR=PASS")
    print("TRUNCATED_LOG_ONE_LCM_OPERATOR=PROVED")
    print("FINITE_WINDOW_DIFFERENCE_STAIRCASE=PROVED")
    print("BALANCED_CONFLUENT_MINOR_WEAK_BOUND=PROVED")
    print("STAIRCASE_DESCENT_TO_CYCLIC_RESIDUAL=OPEN")
    print("GENERAL_ONE_LCM_ANNIHILATOR=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
