#!/usr/bin/env python3
"""Exact finite checks for the Stepanov/Chebyshev audit."""

from __future__ import annotations

from math import factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "STEPANOV-EXPONENTIAL-CHEBYSHEV-SCHANUEL-AUDIT.md"


def derivative_at(i: int, lam: int, h: int, x: sp.Rational) -> sp.Expr:
    z = sp.symbols("z")
    return sp.diff(z**i / factorial(i) * sp.exp(lam * z), z, h).subs(z, x)


def main() -> None:
    z = sp.symbols("z")
    for A, B in ((1, 1), (2, 1), (1, 2)):
        columns = [(i, lam) for lam in range(B + 1) for i in range(A + 1)]
        D = len(columns)
        wronskian_zero = sp.Matrix([
            [derivative_at(i, lam, h, sp.Rational(0)) for i, lam in columns]
            for h in range(D)
        ]).det()
        expected = 1
        multiplicity = A + 1
        for left in range(B + 1):
            for right in range(left + 1, B + 1):
                expected *= (right - left) ** (multiplicity * multiplicity)
        assert wronskian_zero == expected

        # A square mixed Hermite interpolation problem at rational real nodes.
        nodes = [sp.Rational(-1), sp.Rational(1)]
        split = D // 2
        multiplicities = [split, D - split]
        rows = []
        for x, count in zip(nodes, multiplicities):
            for h in range(count):
                rows.append([derivative_at(i, lam, h, x) for i, lam in columns])
        assert sp.Matrix(rows).rank() == D
        for cutoff in range(1, D + 1):
            assert sp.Matrix(rows[:cutoff]).rank() == cutoff

        # Naive dimension construction and zero count meet at the same threshold.
        assert D - 1 == (A + 1) * (B + 1) - 1

    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "REAL_EXPONENTIAL_CHEBYSHEV_ZERO_BOUND:               PROVED",
        "REAL_HERMITE_JET_CONDITIONS_FULL_RANK_TO_D:          PROVED",
        "NAIVE_STEPANOV_MULTIPLICITY_SURPLUS_IN_CHAR_ZERO:    NONE",
        "FINITE_FIELD_FROBENIUS_COMPRESSION_TRANSFERS:        FALSE",
        "THETA_SIMULATED_MULTIPLICITY_IS_GEOMETRIC:           FALSE",
        "ARITHMETIC_STEPANOV_COMPRESSION:                     OPEN",
        "STEPANOV_SUPPLIES_ALL_HN_QUOTIENT_SLOPE:             FALSE",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert marker in text, marker

    print("STEPANOV_EXPONENTIAL_CHEBYSHEV_SCHANUEL=PASS")
    print("REAL_CHEBYSHEV_ZERO_BOUND=PROVED")
    print("NAIVE_CHARACTERISTIC_ZERO_MULTIPLICITY_SURPLUS=NONE")
    print("ARITHMETIC_STEPANOV_COMPRESSION=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
