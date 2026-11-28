"""Exact audit for the origin-jet adjacent quotient splitting."""

from __future__ import annotations

from math import ceil, comb, factorial, gcd, prod
from pathlib import Path

import sympy as sp
from flint import fmpz_mat

from block_confluent_node_capacity import hermite_denominator, matrix
from check_t4_growing_level_top_smith_rankone import (
    origin_matrix,
    read_on_kernel,
    saturated_kernel_rows,
    smith_factors,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ORIGIN-JET-ADJACENT-QUOTIENT-HEIGHT-AUDIT.md"


def adjacent_divided_inverse(A: int, B: int, T: int, q: int) -> None:
    b = B + 1
    multiplicity = ceil((T + q) / b)
    assert multiplicity - 1 <= A
    dimension = b * multiplicity
    square = matrix(dimension, list(range(b)), multiplicity)
    target = sp.zeros(dimension, q)
    target[T : T + q, :] = sp.eye(q)
    denominator = hermite_denominator(b, multiplicity)
    divided = denominator * square.inv() * target
    assert all(value.q == 1 for value in divided)
    assert square[:T, :] * divided == sp.zeros(T, q)
    assert square[T : T + q, :] * divided == denominator * sp.eye(q)

    # Convert x_(j,i) Z^i/i! to the literal ordinary monomial lattice.
    clearing = factorial(max(0, multiplicity - 1))
    ordinary = sp.zeros(dimension, q)
    for j in range(b):
        for i in range(multiplicity):
            row = j * multiplicity + i
            ordinary[row, :] = clearing * divided[row, :] / factorial(i)
    assert all(value.q == 1 for value in ordinary)
    literal = sp.Matrix(origin_matrix(multiplicity - 1, B, T + q))
    assert literal[:T, :] * ordinary == sp.zeros(T, q)
    assert literal[T : T + q, :] * ordinary == (
        clearing * denominator * sp.eye(q)
    )


def determinantal_divisor(rows: list[list[int]]) -> int:
    return prod(smith_factors(rows))


def adjacent_smith_identity(A: int, B: int, T: int, q: int) -> list[int]:
    old = origin_matrix(A, B, T)
    enlarged = origin_matrix(A, B, T + q)
    kernel = saturated_kernel_rows(old)
    induced = read_on_kernel(enlarged[T : T + q], kernel)
    factors = smith_factors(induced)
    assert len(factors) == q
    assert prod(factors) == determinantal_divisor(enlarged) // determinantal_divisor(old)
    return factors


def check_examples() -> None:
    for parameters in (
        (2, 2, 4, 2),
        (3, 4, 8, 3),
        (4, 4, 9, 4),
    ):
        adjacent_divided_inverse(*parameters)
    assert adjacent_smith_identity(2, 2, 4, 2) == [2, 2]
    assert adjacent_smith_identity(3, 4, 8, 3) == [16, 48, 48]
    for A in range(1, 5):
        for B in range(1, 5):
            ambient = (A + 1) * (B + 1)
            for q in range(1, min(A, B, 3) + 1):
                for T in range(1, min(ambient - q, 7) + 1):
                    adjacent_smith_identity(A, B, T, q)


def check_active_exponents() -> None:
    t = sp.Rational(27, 20)
    b = sp.Rational(3, 5)
    q = sp.Rational(3, 5)
    allowance = sp.Integer(1)
    inverse_exponent = max(t, b, q)
    ordinary_conversion_exponent = t - b
    assert inverse_exponent == sp.Rational(27, 20)
    assert inverse_exponent > allowance
    assert ordinary_conversion_exponent == sp.Rational(3, 4)
    assert ordinary_conversion_exponent < allowance


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "ADJACENT_RATIONAL_RIGHT_INVERSE:                    PROVED",
        "ORDINARY_MONOMIAL_CLEARING_FACTOR:                  (m-1)!",
        "UNIT_INTEGRAL_RIGHT_INVERSE_IN_GENERAL:             FALSE",
        "EXPLICIT_SPLITTING_CLOSES_ACTIVE_HEIGHT_GATE:       FALSE",
        "ACTIVE_REDUNDANCY_SENSITIVE_SMALL_SPLITTING:         OPEN",
        "IMPLIES_TRUNCATED_LOG_TAIL_SURJECTIVITY:             FALSE",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text, marker


if __name__ == "__main__":
    check_examples()
    check_active_exponents()
    check_report_contract()
    print("T4_ORIGIN_JET_ADJACENT_QUOTIENT_HEIGHT=PASS")
    print("ACTIVE_REDUNDANCY_SENSITIVE_SMALL_SPLITTING=OPEN")
    print("SCHANUEL_PROVED=FALSE")
