#!/usr/bin/env python3
"""Exact audit of (H-1)! against operator-Vandermonde local gains."""

from __future__ import annotations

from fractions import Fraction
from math import factorial, gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-UNIVERSAL-EXTRACTION-MULTIPLIER-SIMULATED-MULTIPLICITY-AUDIT.md"
X = sp.symbols("X")


def valuation(integer: int, prime: int) -> int:
    integer = abs(integer)
    result = 0
    while integer and integer % prime == 0:
        integer //= prime
        result += 1
    return result


def legendre_factorial(n: int, prime: int) -> int:
    result = 0
    power = prime
    while power <= n:
        result += n // power
        power *= prime
    return result


def factorial_sum(depth: int, prime: int) -> int:
    return sum(legendre_factorial(j, prime) for j in range(depth))


def floor_sum_formula(depth: int, prime: int) -> int:
    result = 0
    power = prime
    while power < depth:
        quotient, remainder = divmod(depth, power)
        result += (
            power * quotient * (quotient - 1) // 2
            + remainder * quotient
        )
        power *= prime
    return result


def raw_gain(depth: int, prime: int) -> int:
    node = depth * (depth - 1) // 2 if prime == 3 else 0
    return node + factorial_sum(depth, prime)


def moment_matrix(depth: int) -> sp.Matrix:
    return sp.Matrix(
        depth,
        depth,
        lambda h, j: 3**j * j**h,
    )


def smith_and_local_checks() -> None:
    primes = (2, 3, 5, 7, 11)
    for depth in range(1, 9):
        matrix = moment_matrix(depth)
        normal = smith_normal_form(matrix, domain=ZZ)
        diagonal = [abs(int(normal[i, i])) for i in range(depth)]
        expected = [3**j * factorial(j) for j in range(depth)]
        assert diagonal == expected

        determinant = (
            3 ** (depth * (depth - 1) // 2)
            * sp.prod(factorial(j) for j in range(depth))
        )
        assert abs(int(matrix.det())) == determinant
        for prime in primes:
            gain = raw_gain(depth, prime)
            correction = legendre_factorial(depth - 1, prime)
            residual = max(gain - correction, 0)
            expected_residual = (
                depth * (depth - 1) // 2 if prime == 3 else 0
            ) + sum(
                legendre_factorial(j, prime)
                for j in range(max(0, depth - 1))
            )
            assert factorial_sum(depth, prime) == floor_sum_formula(depth, prime)
            assert gain == valuation(int(determinant), prime)
            assert correction == valuation(factorial(depth - 1), prime)
            assert residual == expected_residual


def extraction_row(a_degree: int, depth: int) -> tuple[sp.Matrix, int]:
    polynomial = sp.expand(
        (-1) ** (depth - 1)
        * sp.prod(X - j for j in range(1, depth))
    )
    coefficients = [int(polynomial.coeff(X, h)) for h in range(depth)]
    row = sp.zeros(1, depth * (a_degree + 1))
    for h in range(depth):
        for k in range(min(a_degree, h) + 1):
            n = h - k
            row[0, n * (a_degree + 1) + k] += (
                (-1) ** k
                * factorial(h)
                // factorial(n)
                * coefficients[h]
            )
    return row, sum(abs(int(value)) for value in row)


def operator_matrix(a_degree: int, depth: int) -> sp.Matrix:
    rows = []
    for h in range(depth):
        for d in range(a_degree + 1):
            row = []
            for j in range(depth):
                for i in range(a_degree + 1):
                    k = i - d
                    value = 0
                    if 0 <= k <= h:
                        value = (
                            3**j
                            * sp.binomial(h, k)
                            * factorial(i)
                            // factorial(d)
                            * j ** (h - k)
                        )
                    row.append(value)
            rows.append(row)
    return sp.Matrix(rows)


def extraction_checks() -> None:
    for a_degree in range(0, 4):
        for depth in range(1, 8):
            matrix = operator_matrix(a_degree, depth)
            row, row_l1 = extraction_row(a_degree, depth)
            target = sp.zeros(1, matrix.cols)
            target[0, 0] = factorial(depth - 1)
            assert row * matrix == target
            assert factorial(depth) <= row_l1
            assert row_l1 <= factorial(depth) * depth * factorial(depth - 1)

            content = 0
            for value in row:
                content = gcd(content, abs(int(value)))
            assert content == 1


def table_checks() -> None:
    expected = {
        2: ((0, 0, 0), (1, 0, 1), (0, 0, 0), (0, 0, 0)),
        3: ((1, 1, 0), (3, 0, 3), (0, 0, 0), (0, 0, 0)),
        4: ((2, 1, 1), (7, 1, 6), (0, 0, 0), (0, 0, 0)),
        5: ((5, 3, 2), (12, 1, 11), (0, 0, 0), (0, 0, 0)),
        6: ((8, 3, 5), (18, 1, 17), (1, 1, 0), (0, 0, 0)),
        8: ((16, 4, 12), (35, 2, 33), (3, 1, 2), (1, 1, 0)),
        10: ((30, 7, 23), (58, 4, 54), (5, 1, 4), (3, 1, 2)),
    }
    for depth, row in expected.items():
        actual = []
        for prime in (2, 3, 5, 7):
            gain = raw_gain(depth, prime)
            correction = legendre_factorial(depth - 1, prime)
            actual.append((gain, correction, max(gain - correction, 0)))
        assert tuple(actual) == row


def exponent_checks() -> None:
    rho = Fraction(33, 50)
    t0 = Fraction(6, 5)
    u = Fraction(27, 20)
    assert 2 * rho == Fraction(33, 25)
    assert u - 2 * rho == Fraction(3, 100)
    assert u - rho == Fraction(69, 100)
    assert rho < u - rho
    assert t0 + 2 * rho == Fraction(63, 25) > u
    assert t0 + rho == Fraction(93, 50) > u
    assert 2 * rho < u
    assert 3 * rho > u


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "UNIVERSAL_EXTRACTION_MULTIPLIER: (H-1)!",
        "SINGLE_CONSTANT_RETURN_FACTOR: c_H",
        "SINGLE_CONSTANT_GUARANTEED_CORRECTED_GAIN: 0",
        "R_FOLD_CONSTANT_RETURN_FACTOR: c_H^r",
        "R_FOLD_CONSTANT_GUARANTEED_CORRECTED_GAIN: 0",
        "FULL_BLOCK_RAW_GAIN: v_p(D_H)",
        "FULL_BLOCK_CORRECTED_BEFORE_SMITH: v_p(D_H)-v_p(c_H)",
        "FULL_BLOCK_SMITH_COST: v_p(D_H)",
        "FULL_BLOCK_NET_AFTER_SMITH_AND_RETURN: 0",
        "P3_FORMAL_NU_THRESHOLD_FOR_R_BLOCKS: kappa>=3/100",
        "P3_FORMAL_WINDOW_SURVIVES_SMITH: FALSE",
        "SINGLE_BLOCK_CORRECTED_GAIN_IS_NU_SCALE: FALSE",
        "R_LE_N_RHO_EXTRACTION_HEIGHT_SUBCRITICAL: TRUE",
        "ALL_A_PLUS_1_BLOCK_EXTRACTION_HEIGHT_SUBCRITICAL: FALSE",
        "CURRENT_SCALAR_EVALUATION_R_FOLD_RETURN_FOR_R_GE_2: ZERO",
        "C_H_IS_SAME_COMMONROY_SIMULATED_MULTIPLICITY_PROVIDER: FALSE",
        "UniversalMultiplierCommonRoyReturn",
        "GATE_I / SCHANUEL: OPEN",
    ):
        assert token in text, token


def main() -> None:
    smith_and_local_checks()
    extraction_checks()
    table_checks()
    exponent_checks()
    report_contract()
    print("moment Smith factors: 3^j*j!, H=1..8")
    print("local gains/corrections: exact at p=2,3,5,7,11")
    print("single/r-fold extraction corrected gain: 0")
    print("complete-block raw gain equals complete-block Smith cost")
    print("formal p=3 N^u threshold kappa=3/100; eliminated by Smith owner")
    print("T4_UNIVERSAL_EXTRACTION_MULTIPLIER_SIMULATED_MULTIPLICITY: PASS")


if __name__ == "__main__":
    main()
