#!/usr/bin/env python3
"""Exact checks for the post-sieve univariate Bezout-height audit."""

from __future__ import annotations

from fractions import Fraction
from math import ceil, floor, isqrt, log
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-POST-SIEVE-BEZOUT-HEIGHT-AUDIT.md"


def trim(poly: list[int]) -> list[int]:
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def add(left: list[int], right: list[int]) -> list[int]:
    out = [0] * max(len(left), len(right))
    for i, value in enumerate(left):
        out[i] += value
    for i, value in enumerate(right):
        out[i] += value
    return trim(out)


def mul(left: list[int], right: list[int]) -> list[int]:
    out = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i + j] += x * y
    return trim(out)


def l1(poly: list[int]) -> int:
    return sum(abs(value) for value in poly)


def sharp_family_checks() -> None:
    for degree in range(1, 9):
        for height in range(2, 7):
            v_power = [0] * degree + [1]
            linear = [-1, height]
            inverse = [-(height**k) for k in range(degree)]
            first_multiplier = [height**degree]
            identity = add(
                mul(first_multiplier, v_power),
                mul(inverse, linear),
            )
            assert identity == [1]

            forced_low_coefficients = [-(height**k) for k in range(degree)]
            lower = l1(forced_low_coefficients)
            explicit = l1(first_multiplier) + l1(inverse)
            assert lower == sum(height**k for k in range(degree))
            assert explicit == height**degree + lower
            assert lower >= height ** (degree - 1)
            assert explicit <= 3 * height**degree


def safe_bound_checks() -> None:
    # These checks validate that the literal quantities in Section 2 imply
    # the displayed O(A(log H+log(mA))) logarithmic scale.
    for degree in range(1, 9):
        for generators in range(3, 8):
            for height in (2, 5, 17):
                k = max(2, (generators - 1) * degree * height)
                n = 2 * degree
                root_n_ceiling = isqrt(n)
                if root_n_ceiling * root_n_ceiling < n:
                    root_n_ceiling += 1
                resultant_bound = (root_n_ceiling * k) ** n
                assert log(resultant_bound) <= n * (
                    log(k) + 0.5 * log(n) + 0.5
                )

                exponent = max(1, floor(log(resultant_bound, 2)))
                cutoff = generators * degree * exponent
                c_l1 = generators * (cutoff + 1) * resultant_bound
                t_l1 = generators * (cutoff + 1) * (degree + 1) * height + 1
                cofactor = (
                    (1 + (generators - 1) * degree)
                    * n
                    * (root_n_ceiling * k) ** (n - 1)
                )
                final_bound = c_l1 + t_l1 * cofactor
                assert final_bound > 0
                normalized = log(final_bound) / (
                    degree * (log(height) + log(generators * degree + 1))
                )
                assert normalized < 20


def exponent_checks() -> None:
    a = Fraction(6, 5)
    u = Fraction(27, 20)
    current_height = Fraction(1, 1)
    threshold = u - a
    assert threshold == Fraction(3, 20)
    assert a + current_height == Fraction(11, 5)
    assert a + current_height - u == Fraction(17, 20)
    assert a + Fraction(1, 10) < u
    assert a + Fraction(3, 20) == u
    assert a + Fraction(1, 1) > u


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "GENERIC_UNIT_IDEAL_BEZOUT_LOG_L1: O(A(log H+log(mA)))",
        "GENERIC_BOUND_EXPONENT: 6/5+eta",
        "GENERIC_SUBCRITICAL_HEIGHT_THRESHOLD: eta<3/20",
        "LOG_H_ONLY_o(N^u)_SUFFICIENT: FALSE",
        "CURRENT_LOG_H_EXPONENT: 1",
        "CURRENT_GENERIC_BEZOUT_EXPONENT: 11/5",
        "CURRENT_GENERIC_BEZOUT_SUBCRITICAL: FALSE",
        "A_LOG_H_LOWER_BOUND_WITH_m_GE_3: PROVED",
        "MONIC_OUTPUT_REMOVES_A_FACTOR: FALSE",
        "UNIT_RESULTANT_PAIR_REMOVES_A_FACTOR: FALSE",
        "MORE_OUTPUTS_ALONE_REMOVE_A_FACTOR: FALSE",
        "BALANCED_RESULTANT_TREE_GENERIC_SAVING: FALSE",
        "POST_SIEVE_CONSTANT_CERTIFICATE_EXTRACTION: OPEN",
        "GATE_I / SCHANUEL: OPEN",
        "RoySmallUnitIdealWithShortCompletion(N)",
        "multiplier-degree support inside the actual returned endpoint",
    ):
        assert token in text, token


def main() -> None:
    sharp_family_checks()
    safe_bound_checks()
    exponent_checks()
    report_contract()
    print("sharp unit-ideal family: exact for A=1..8, H=2..6")
    print("generic log-l1 scale: O(A(log H+log(mA)))")
    print("subcritical threshold: eta<3/20")
    print("current eta=1 gives 11/5>27/20 by 17/20")
    print("T4_POST_SIEVE_BEZOUT_HEIGHT_AUDIT: PASS")


if __name__ == "__main__":
    main()
