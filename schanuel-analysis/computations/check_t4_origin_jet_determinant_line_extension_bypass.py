"""Exact checks for the origin-jet determinant-line extension bypass."""

from __future__ import annotations

from fractions import Fraction
from math import prod
from pathlib import Path

from sympy import Matrix

from check_t4_growing_level_top_smith_rankone import origin_matrix, smith_factors


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ORIGIN-JET-DETERMINANT-LINE-EXTENSION-BYPASS.md"


def delta(A: int, B: int, rows: int) -> int:
    if rows == 0:
        return 1
    return prod(smith_factors(origin_matrix(A, B, rows)))


def gram_det(A: int, B: int, rows: int) -> int:
    if rows == 0:
        return 1
    matrix = Matrix(origin_matrix(A, B, rows))
    return int((matrix * matrix.T).det())


def check_packet(A: int, B: int, T: int, q: int) -> None:
    rank_one_squared = Fraction(1)
    for s in range(T, T + q):
        g = delta(A, B, s + 1) // delta(A, B, s)
        kappa = Fraction(gram_det(A, B, s + 1), gram_det(A, B, s))
        quotient_squared = Fraction(g * g, 1) / kappa
        kernel_covol_ratio_squared = (
            Fraction(gram_det(A, B, s), delta(A, B, s) ** 2)
            / Fraction(gram_det(A, B, s + 1), delta(A, B, s + 1) ** 2)
        )
        assert quotient_squared == kernel_covol_ratio_squared
        rank_one_squared *= quotient_squared

    adjacent_index = delta(A, B, T + q) // delta(A, B, T)
    window_squared = Fraction(
        adjacent_index**2 * gram_det(A, B, T),
        gram_det(A, B, T + q),
    )
    assert rank_one_squared == window_squared


def check_extension_disappears_only_in_full_determinant() -> None:
    for m in (0, 1, 7, 101):
        deep = Matrix([[1, 0]])
        lift = Matrix([[m, 1]])
        full = deep.col_join(lift)
        assert abs(int(full.det())) == 1
        assert sum(int(x) ** 2 for x in lift) == m * m + 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "WINDOW_QUOTIENT_COVOLUME_TELESCOPES:                PROVED",
        "BOST_EXTENSION_DISTANCE_ENTERS_FULL_DETERMINANT:    FALSE",
        "INDIVIDUAL_SHORT_LIFTS_FOLLOW_FROM_DETERMINANT:      FALSE",
        "ROY_PAIRED_ANALYTIC_OWNERSHIP_FROM_THIS_IDENTITY:    FALSE",
        "SAME_OBJECT_DETERMINANT_ROUTE_MAY_BYPASS_DELTA:      TRUE",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert marker in text, marker


if __name__ == "__main__":
    for packet in ((2, 2, 4, 2), (3, 4, 8, 3), (4, 4, 9, 4)):
        check_packet(*packet)
    check_extension_disappears_only_in_full_determinant()
    check_report_contract()
    print("T4_ORIGIN_JET_DETERMINANT_LINE_EXTENSION_BYPASS=PASS")
    print("SHORT_GRADED_CONTENT_GENERATORS=OPEN_FOR_VECTOR_LEVEL")
    print("SCHANUEL_PROVED=FALSE")
