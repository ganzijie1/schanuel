#!/usr/bin/env python3
"""Checks the multiderivation Euler divided-power supplier audit."""

from fractions import Fraction
from math import comb, factorial
from pathlib import Path

import sympy as sp


def check_binomial_spectral_basis() -> None:
    for bound in range(1, 8):
        matrix = sp.Matrix(
            [[comb(j, b) if j >= b else 0 for j in range(bound + 1)]
             for b in range(bound + 1)]
        )
        assert matrix.det() == 1
        assert matrix.rank() == bound + 1


def check_stirling_change_of_basis() -> None:
    x = sp.symbols("x")
    for r in range(8):
        rhs = sum(
            sp.functions.combinatorial.numbers.stirling(r, b, kind=2)
            * factorial(b)
            * sp.prod(x - t for t in range(b)) / factorial(b)
            for b in range(r + 1)
        )
        assert sp.expand(rhs - x**r) == 0


def check_rectangular_rank() -> None:
    # D=d/dZ+E at (0,1), followed by binom(E,b).
    for additive_degree in range(1, 4):
        for multiplicative_degree in range(1, 4):
            rows = []
            for k in range(additive_degree + 1):
                for b in range(multiplicative_degree + 1):
                    row = []
                    for i in range(additive_degree + 1):
                        for j in range(multiplicative_degree + 1):
                            value = 0
                            for r in range(min(i, k) + 1):
                                value += (
                                    comb(k, r)
                                    * factorial(i) // factorial(i - r)
                                    * j ** (k - r)
                                    * (comb(j, b) if j >= b else 0)
                                )
                            row.append(value)
                    rows.append(row)
            matrix = sp.Matrix(rows)
            expected = (additive_degree + 1) * (multiplicative_degree + 1)
            assert matrix.rank() == expected


def check_finite_difference_counterexample() -> None:
    for order in range(1, 9):
        values = [comb(x, order) if x >= order else 0 for x in range(order + 1)]
        difference = sum(
            (-1) ** (order - x) * comb(order, x) * values[x]
            for x in range(order + 1)
        )
        assert difference == 1


def check_fixed_prime_theta_collapse() -> None:
    for prime in [2, 3, 5, 7, 11]:
        for exponent in range(3 * prime + 1):
            assert (pow(exponent, prime, prime) - exponent) % prime == 0


def check_exponents() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)
    ordinary_euler = 1 + t0 + t1 - 2 * u
    assert ordinary_euler == Fraction(1, 10)
    assert ordinary_euler < t1

    pade_product = t0 + t1
    assert pade_product == Fraction(9, 5)
    assert pade_product > u

    all_factorials = 2 * t1
    assert all_factorials == Fraction(6, 5)
    assert all_factorials < u


def check_document_contract() -> None:
    root = Path(__file__).resolve().parents[1]
    text = (
        root / "T4-MULTIDERIVATION-EULER-DIVIDED-POWER-SUPPLIER-AUDIT.md"
    ).read_text(encoding="utf-8")
    for anchor in [
        "EULER_DIVIDED_PACKET_RANK:                 (K+1)(H+1)",
        "BINOMIAL_BASIS_REDUCES_CONSTRAINT_COUNT:   FALSE",
        "ORDINARY_AVAILABLE_EULER_EXPONENT:         1/10",
        "MAHLER_PADE_MATCHED_COST_EXPONENT:          9/5",
        "ALL_LEVEL_FACTORIAL_COST_EXPONENT:          6/5",
        "MULTILEVEL_THETA_TRANSVERSE_JET_SUPPLIER:   OPEN",
        "SCHANUEL_PROVED:                            FALSE",
    ]:
        assert anchor in text


def main() -> None:
    check_binomial_spectral_basis()
    check_stirling_change_of_basis()
    check_rectangular_rank()
    check_finite_difference_counterexample()
    check_fixed_prime_theta_collapse()
    check_exponents()
    check_document_contract()
    print("T4_MULTIDERIVATION_EULER_DIVIDED_POWER_SUPPLIER: PASS")
    print("ORDINARY_EULER_DEPTH: 1/10 < 3/5 REQUIRED")
    print("PADE_MATCHED_COST: 9/5 > 27/20")
    print("FINITE_FACTORIAL_LEDGER: 6/5 < 27/20")
    print("COMMON_ARCHIMEDEAN_SMALLNESS: OPEN")


if __name__ == "__main__":
    main()
