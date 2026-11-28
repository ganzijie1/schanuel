"""Checks for the quotient-aware Taylor covering entropy obstruction."""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-QUOTIENT-AWARE-TAYLOR-COVERING-BUDGET-NOGO-AUDIT.md"


def exact_ranks(A: int, B: int) -> tuple[int, int, int]:
    ambient = (A + 1) ** 2 * (B + 1) ** 2
    ideal = (A + 1) ** 2 * (B - 2) * (B + 1)
    quotient = 3 * (A + 1) ** 2 * (B + 1)
    assert ambient - ideal == quotient
    return ambient, ideal, quotient


def check_rank_formulas_and_fibre_count() -> None:
    for A in range(1, 8):
        for B in range(3, 9):
            L, ideal_rank, R = exact_ranks(A, B)
            assert ideal_rank == L - R
            for X in (1, 2, 3):
                source = (X + 1) ** L
                quotient_classes = (X + 1) ** R
                fibre = (X + 1) ** (L - R)
                assert source == quotient_classes * fibre


def check_active_entropy_exponents() -> None:
    a, b, d, u = F(6, 5), F(3, 5), F(1), F(27, 20)
    source_entropy = 2 * a + 2 * b + d
    analytic_boxes = 3 * u
    quotient_entropy = 2 * a + b + d
    ideal_codimension = 2 * a + b
    box_codimension = analytic_boxes - d
    assert source_entropy == F(23, 5)
    assert analytic_boxes == F(81, 20)
    assert source_entropy - analytic_boxes == F(11, 20)
    assert quotient_entropy == F(4)
    assert quotient_entropy - analytic_boxes == -F(1, 20)
    assert ideal_codimension == F(3)
    assert box_codimension == F(61, 20)
    assert ideal_codimension < box_codimension < 2 * a + 2 * b


def check_finite_separated_quotient_model() -> None:
    X, L, R = 1, 12, 6
    points = list(product(range(X + 1), repeat=L))
    bins: dict[tuple[int, ...], list[tuple[int, ...]]] = {}
    for point in points:
        bins.setdefault(point[:R], []).append(point)
    assert len(points) == 2**12
    assert len(bins) == 2**6
    assert {len(fibre) for fibre in bins.values()} == {2**6}

    zero_bin = bins[(0,) * R]
    anchor = sp.zeros(L, 1)
    differences = []
    for index in range(R):
        point = [0] * L
        point[R + index] = 1
        vector = sp.Matrix(point) - anchor
        differences.append(vector)
    frame = sp.Matrix.hstack(*differences)
    quotient_projection = sp.Matrix.hstack(sp.eye(R), sp.zeros(R, L - R))
    assert frame.rank() == 6
    assert quotient_projection.rank() == 6
    assert quotient_projection * frame == sp.zeros(R, R)
    assert all(tuple(vector) in zero_bin for vector in differences)

    # Six prescribed nonzero quotient classes are separated into distinct bins.
    prescribed = []
    for index in range(R):
        point = [0] * L
        point[index] = 1
        prescribed.append(tuple(point))
    assert len({point[:R] for point in prescribed}) == R
    assert len({next(label for label, fibre in bins.items() if point in fibre) for point in prescribed}) == R


def check_maximum_fibre_threshold() -> None:
    # If every analytic cell were contained in one quotient class, its size
    # could be X^(L-R).  The averaging argument beats this only when the
    # quotient class count exceeds the analytic box count.
    X, L, R = 3, 10, 4
    source = (X + 1) ** L
    max_one_class = (X + 1) ** (L - R)
    quotient_classes = (X + 1) ** R
    assert source // max_one_class == quotient_classes
    # For affine quotient span at most five, replace R by R-5 when R>5.
    X, L, R = 2, 14, 8
    max_rank_five_cell = (X + 1) ** (L - R + 5)
    assert (X + 1) ** L // max_rank_five_cell == (X + 1) ** (R - 5)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "TOTAL_TAYLOR_BOX_VOLUME_MARGIN:                       POSITIVE_11_OVER_20",
        "TRIPLE_IDEAL_QUOTIENT_ENTROPY_MARGIN:                 NEGATIVE_1_OVER_20",
        "COUNTING_FORCES_CROSS_QUOTIENT_COLLISION:             FALSE_BY_BUDGET",
        "PRESCRIBED_SIX_QUOTIENT_CLASSES_FROM_HOMOGENEOUS_BOX: FALSE",
        "FINITE_LINEAR_SEPARATED_QUOTIENT_MODEL:               CONSTRUCTED",
        "QUOTIENT_COVERING_RADIUS_BOUND:                       OPEN",
        "PRESCRIBED_B3_SIX_VECTOR_SELECTION:                   OPEN",
        "FIXED_B3_SAME_LABELLED_EXTERIOR_SURVIVAL:             OPEN",
        "MULTIVARIATE_ROY_HALO_PROVIDER:                       OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_rank_formulas_and_fibre_count()
    check_active_entropy_exponents()
    check_finite_separated_quotient_model()
    check_maximum_fibre_threshold()
    check_report_contract()
    print("T4_R2_QUOTIENT_AWARE_TAYLOR_COVERING_BUDGET_NOGO=PASS")
    print("TOTAL_TAYLOR_BOX_VOLUME_MARGIN=POSITIVE_11_OVER_20")
    print("TRIPLE_IDEAL_QUOTIENT_ENTROPY_MARGIN=NEGATIVE_1_OVER_20")
    print("COUNTING_FORCES_CROSS_QUOTIENT_COLLISION=FALSE_BY_BUDGET")
    print("QUOTIENT_COVERING_RADIUS_BOUND=OPEN")
    print("PRESCRIBED_B3_SIX_VECTOR_SELECTION=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
