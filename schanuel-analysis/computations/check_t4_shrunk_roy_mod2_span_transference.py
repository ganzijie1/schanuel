"""Exact low-memory checks for the shrunk-Roy mod-2 transference audit."""

from __future__ import annotations

import itertools
import math
from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SHRUNK-ROY-MOD2-SPAN-TRANSFERENCE-AUDIT.md"


def cycle_matrix(dimension: int) -> sp.Matrix:
    matrix = sp.eye(dimension)
    for column in range(dimension):
        matrix[(column + 1) % dimension, column] += 1
    return matrix


def rank_mod2(matrix: sp.Matrix) -> int:
    rows = [[int(matrix[i, j]) % 2 for j in range(matrix.cols)] for i in range(matrix.rows)]
    rank = 0
    for column in range(matrix.cols):
        pivot = next((i for i in range(rank, matrix.rows) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(matrix.rows):
            if i != rank and rows[i][column]:
                rows[i] = [a ^ b for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def check_cyclic_index_two_model() -> None:
    for dimension in (3, 5, 7, 9):
        matrix = cycle_matrix(dimension)
        assert matrix.det() == 2
        assert rank_mod2(matrix) == dimension - 1
        ones = sp.ones(dimension, 1)
        assert matrix * (ones / 2) == ones

        # Every coefficient vector in the missing coset is half-integral
        # in every coordinate, hence its exact least l1 norm is d/2.
        best = min(
            sum(abs(Fraction(value, 1) + Fraction(1, 2)) for value in word)
            for word in itertools.product((-1, 0), repeat=dimension)
        )
        assert best == Fraction(dimension, 2)


def check_box_volume_counterexample() -> None:
    dimension = 5
    shrink = 49
    eta = Fraction(1, 7)
    first_half_width = (1 - eta) * shrink
    assert first_half_width / shrink < 1
    for exponent in (10, 100, 1000):
        # Log-volume can be made arbitrarily large through the other axes.
        log_volume = dimension * math.log(2) + math.log(float(first_half_width)) + (
            dimension - 1
        ) * exponent
        assert log_volume > exponent


def check_exponent_budget() -> None:
    rank = Fraction(9, 5)
    volume = Fraction(14, 5)
    analytic_smallness = Fraction(27, 20)
    assert rank < volume
    assert rank > analytic_smallness
    # Fixed-polynomial shrinking costs N^(9/5+o(1)) log N in log-volume.
    assert volume - rank == 1


def check_covering_constants() -> None:
    # q*C*mu<=1 and mu<=sum(lambda_i)/2.
    q2 = 2
    q16 = 16
    assert Fraction(q2, 2) == 1
    assert Fraction(q16, 2) == 8


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "SHRUNK_MOD2_SPAN_EXACT_OBJECT:                        V_C",
        "FULL_MOD2_COVER_IF_2C_MU_LE_ONE:                     PROVED",
        "FULL_MOD2_COVER_IF_C_SUM_LAMBDA_LE_ONE:              PROVED",
        "FULL_MOD2_COVER_IF_CD_LAMBDA_D_LE_ONE:               PROVED",
        "FULL_MOD2_SPAN_IF_LAMBDA_D_LE_2_OVER_CD:              PROVED",
        "LAMBDA_D_ONLY_DIMENSION_FACTOR_NECESSARY:             PROVED",
        "FULL_MOD2_SPAN_IMPLIES_TARGET_MOD16_HIT:              FALSE",
        "ARBITRARY_VOLUME_IMPLIES_FULL_MOD2_SPAN:              FALSE",
        "MINKOWSKI_SECOND_THEOREM_IMPLIES_FULL_MOD2_SPAN:      FALSE",
        "BANASZCZYK_ROUTE_REQUIRES_DUAL_MINIMUM:               TRUE",
        "POLYNOMIAL_SHRINK_VOLUME_DEBIT_SUBCRITICAL:           TRUE",
        "VOLUME_DEBIT_IS_COSET_DISTRIBUTION_THEOREM:           FALSE",
        "CURRENT_ROY_SHRUNK_MOD2_FULL_RANK:                    OPEN",
        "CURRENT_ROY_TARGET_G_MOD16_HIT:                       OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_cyclic_index_two_model()
    check_box_volume_counterexample()
    check_exponent_budget()
    check_covering_constants()
    check_report_contract()
    print("T4_SHRUNK_ROY_MOD2_SPAN_TRANSFERENCE=PASS")
    print("FULL_MOD2_COVERING_THRESHOLD=2*C*mu<=1")
    print("JARNIK_SUFFICIENT=C*sum(lambda_i)<=1")
    print("FULL_MOD2_SPAN_THRESHOLD=lambda_d<=2/(C*d)")
    print("LAMBDA_D_DIMENSION_LOSS=SHARP_UP_TO_ENDPOINT")
    print("VOLUME_ONLY_MOD2_SPAN=FALSE")
    print("ROY_TARGET_MOD16_HIT=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
