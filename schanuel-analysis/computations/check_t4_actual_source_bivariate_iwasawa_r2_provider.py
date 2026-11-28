#!/usr/bin/env python3
"""Low-memory checks for a bivariate Iwasawa R2-provider candidate."""

from __future__ import annotations

from fractions import Fraction as F
from math import comb, lcm
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
B3 = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))


def total_basis(cutoff: int) -> tuple[tuple[int, int], ...]:
    return tuple(
        (a, degree - a)
        for degree in range(cutoff)
        for a in range(degree, -1, -1)
    )


def multiplication(cutoff: int, axis: int) -> sp.Matrix:
    basis = total_basis(cutoff)
    index = {label: i for i, label in enumerate(basis)}
    matrix = sp.zeros(len(basis))
    for column, label in enumerate(basis):
        raised = list(label)
        raised[axis] += 1
        raised = tuple(raised)
        if sum(raised) < cutoff:
            matrix[index[raised], column] = 1
    return matrix


def truncation(high: int) -> sp.Matrix:
    low_basis = total_basis(high - 1)
    high_basis = total_basis(high)
    high_index = {label: i for i, label in enumerate(high_basis)}
    result = sp.zeros(len(low_basis), len(high_basis))
    for row, label in enumerate(low_basis):
        result[row, high_index[label]] = 1
    return result


def shift_matrix(degree: int) -> sp.Matrix:
    # Columns are coefficient vectors of (X+1)^j, 0<=j<=degree.
    return sp.Matrix(
        degree + 1,
        degree + 1,
        lambda row, column: comb(column, row) if row <= column else 0,
    )


def derivative_matrix(degree: int) -> sp.Matrix:
    matrix = sp.zeros(degree + 1)
    for column in range(1, degree + 1):
        matrix[column - 1, column] = column
    return matrix


def check_scalar_rank_bound() -> None:
    mu1, mu2 = 2, 5
    rows = sp.Matrix(
        [
            [1, 0, 0],
            [0, mu1, 0],
            [0, mu2, 0],
            [0, 0, mu1**2],
            [0, 0, mu1 * mu2],
            [0, 0, mu2**2],
        ]
    )
    assert rows.rank() == 3


def check_bivariate_b3_owner() -> None:
    x1, x2 = sp.symbols("x1 x2")
    monomials = (1, x1, x2, x1**2, x1 * x2, x2**2)
    ordinary = sp.Matrix(
        [
            [sp.diff(m, x1, a, x2, b).subs({x1: 0, x2: 0}) for m in monomials]
            for a, b in B3
        ]
    )
    assert ordinary == sp.diag(1, 1, 1, 2, 1, 2)
    assert ordinary.det() == 4
    hasse = sp.eye(6)
    assert hasse.det() == 1
    owner = sp.eye(6)[:, 0]
    assert hasse * owner == owner
    assert ordinary * owner == owner


def check_iwasawa_finite_control() -> None:
    for cutoff in range(3, 8):
        m1 = multiplication(cutoff, 0)
        m2 = multiplication(cutoff, 1)
        g1 = sp.eye(m1.rows) + m1
        g2 = sp.eye(m2.rows) + m2
        assert m1 * m2 == m2 * m1
        assert g1 * g2 == g2 * g1
        assert g1.det() == g2.det() == 1
        assert m1**cutoff == sp.zeros(m1.rows)
        assert m2**cutoff == sp.zeros(m2.rows)

        basis = total_basis(cutoff)
        assert tuple(basis[:6]) == B3
        owner = sp.eye(len(basis))[:, 0]
        low_rows = sp.eye(len(basis))[:6, :]
        assert low_rows * owner == sp.Matrix([1, 0, 0, 0, 0, 0])

        if cutoff > 3:
            projection = truncation(cutoff)
            low_g1 = sp.eye(projection.rows) + multiplication(cutoff - 1, 0)
            low_g2 = sp.eye(projection.rows) + multiplication(cutoff - 1, 1)
            assert projection * g1 == low_g1 * projection
            assert projection * g2 == low_g2 * projection
            assert projection[:, :6] == sp.eye(projection.rows)[:, :6]


def check_translation_log_bandwidth() -> None:
    for degree in range(1, 9):
        shift = shift_matrix(degree)
        nilpotent = shift - sp.eye(degree + 1)
        assert nilpotent**degree != sp.zeros(degree + 1)
        assert nilpotent ** (degree + 1) == sp.zeros(degree + 1)
        logarithm = sp.zeros(degree + 1)
        for power in range(1, degree + 1):
            logarithm += F((-1) ** (power + 1), power) * nilpotent**power
        assert logarithm == derivative_matrix(degree)
        denominator = 1
        for power in range(1, degree + 1):
            denominator = lcm(denominator, power)
        assert all((denominator * value).q == 1 for value in logarithm)


def check_exponent_budgets() -> None:
    tuples = (
        (F(6, 5), F(3, 5), F(33, 50), F(27, 20), F(1), F(11, 20), F(9, 20)),
        (F(1), F(7, 15), F(8, 15), F(17, 15), F(1), F(8, 15), F(1, 3)),
    )
    for a, b, k, u, d, volume_margin, continuation_excess in tuples:
        scalar_rank = a + b
        bivariate_rank = 2 * a + 2 * b
        assert bivariate_rank == 2 * scalar_rank
        assert bivariate_rank + d - 3 * u == volume_margin > 0
        assert k < a < u
        assert a + b - u == continuation_excess > 0


def check_report() -> None:
    report = (
        ROOT / "T4-ACTUAL-SOURCE-BIVARIATE-IWASAWA-R2-PROVIDER-AUDIT.md"
    ).read_text(encoding="utf-8")
    required = (
        "ONE-DIRECTION ACTUAL-SOURCE B3 RANK                    AT_MOST_3",
        "MINIMAL EMBEDDING DIMENSION FOR RANK6                  2",
        "TWO-VARIABLE IWASAWA FINITE-LAYER CONTROL              PROVED",
        "SOURCE-VOLUME BUDGET OLD/NEW                           FEASIBLE",
        "ANALYTIC CONTINUATION LOSS OLD/NEW                     SUPERCRITICAL",
        "ACTUAL FULL-RANK BIVARIATE R2 PROVIDER                 NOT_CONSTRUCTED",
        "SCHANUEL_PROVED                                        FALSE",
    )
    for marker in required:
        assert marker in report, marker


def main() -> None:
    check_scalar_rank_bound()
    check_bivariate_b3_owner()
    check_iwasawa_finite_control()
    check_translation_log_bandwidth()
    check_exponent_budgets()
    check_report()
    print("T4_ACTUAL_SOURCE_BIVARIATE_IWASAWA_R2_PROVIDER=PASS")
    print("UNCHANGED_ACTUAL_SOURCE_B3_RANK_MAX=3")
    print("MINIMAL_EMBEDDING_DIMENSION=2")
    print("MINIMAL_LOCAL_ALGEBRA_RANK=6")
    print("IWASAWA_FINITE_LAYER_CONTROL=True")
    print("HASSE_B3_OWNER=1")
    print("ORDINARY_B3_OWNER=4")
    print("BIVARIATE_SOURCE_VOLUME_OLD_MARGIN=11/20")
    print("BIVARIATE_SOURCE_VOLUME_NEW_MARGIN=8/15")
    print("TRANSLATION_LOG_BANDWIDTH=A")
    print("AVAILABLE_K_LT_A=True")
    print("ANALYTIC_CONTINUATION_SUPERCRITICAL=True")
    print("ACTUAL_FULL_RANK_PROVIDER_CONSTRUCTED=False")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
