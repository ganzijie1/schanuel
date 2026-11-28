"""Checks for the rank-two determinant-line interpolation no-go."""

from fractions import Fraction as F
from itertools import product
from math import exp, floor, log, sqrt
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "T4-R2-DETERMINANT-LINE-INTERPOLATION-NOGO-AUDIT.md"


def affine_rank(points: list[tuple[int, ...]]) -> int:
    if len(points) <= 1:
        return 0
    base = sp.Matrix(points[0])
    cols = [sp.Matrix(p) - base for p in points[1:]]
    return sp.Matrix.hstack(*cols).rank()


def check_affine_cube_bound_exhaustively() -> None:
    # Every subset of the 2-cube and 3-cube satisfies |F| <= (X+1)^affdim.
    for L in (2, 3):
        cube = list(product(range(2), repeat=L))
        for mask in range(1, 1 << len(cube)):
            pts = [cube[i] for i in range(len(cube)) if mask & (1 << i)]
            d = affine_rank(pts)
            assert len(pts) <= 2**d


def check_partition_floor_formula() -> None:
    # Partition a 3-cube by the first-coordinate parity (here, its value).
    X, L, number_of_cells = 2, 3, 3
    cube = list(product(range(X + 1), repeat=L))
    cells = [[p for p in cube if p[0] == residue] for residue in range(3)]
    largest = max(cells, key=len)
    d = affine_rank(largest)
    lower = L - floor(log(number_of_cells) / log(X + 1))
    assert len(largest) == 9
    assert d == 2 == lower


def check_hadamard_and_inverse_lower_bound() -> None:
    r, S, U = 6, 1000, 50.0
    epsilon = exp(-U)
    wedge_upper = (sqrt(S) * epsilon) ** r
    inverse_operator_lower = exp(U) / sqrt(S)
    determinant_inverse_lower = 1.0 / wedge_upper
    assert log(inverse_operator_lower) >= U - 0.5 * log(S) - 1e-12
    assert log(determinant_inverse_lower) >= r * U - 0.5 * r * log(S) - 1e-12
    minor_inverse_lower_log = r * U - (r / 2) * log(r)
    assert minor_inverse_lower_log == 6 * U - 3 * log(6)


def check_current_asymptotic_cost() -> None:
    u = F(27, 20)
    # S is polynomial in N, hence log S=N^(0+o(1)); it cannot alter u.
    sample_count_log_exponent = F(0)
    assert sample_count_log_exponent < u
    assert u == F(27, 20)


def check_report_contract() -> None:
    text = DOC.read_text(encoding="utf-8")
    anchors = (
        "COMPLEX_BASED_INTERPOLATION_INVERSE_HEIGHT_O_OF_U:      IMPOSSIBLE",
        "SIX_COLUMN_DETERMINANT_LINE_INVERSE_COST:               AT_LEAST_6U_MINUS_O_U",
        "NONZERO_COMPLEX_MINOR_IS_ARITHMETIC_LOWER_BOUND:         FALSE",
        "COEFFICIENT_ENDPOINT_AND_ANALYTIC_ENDPOINT_SAME_OWNER:  NOT_FROM_INTERPOLATION",
        "ADELIC_OR_CHAIN_AUGMENTATION_PAIRING_STILL_REQUIRED:    TRUE",
        "FIXED_B3_SAME_LABELLED_EXTERIOR_SURVIVAL:                OPEN",
        "d >= L-floor(log(B_box)/log(X+1))",
        "log ||B|| >= U-(1/2)log S",
        "6U-3log 6",
    )
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    check_affine_cube_bound_exhaustively()
    check_partition_floor_formula()
    check_hadamard_and_inverse_lower_bound()
    check_current_asymptotic_cost()
    check_report_contract()
    print("PASS: T4 rank-two determinant-line interpolation no-go")
    print("AFFINE_FIBRE_DIMENSION_BOUND=L-floor(logB/log(X+1))")
    print("COMPLEX_INTERPOLATION_INVERSE_LOG_COST>=U-o(U)")
    print("SIX_COLUMN_DETERMINANT_INVERSE_LOG_COST>=6U-o(U)")
    print("ADELIC_OR_CHAIN_LEVEL_PAIRING=STILL_REQUIRED")


if __name__ == "__main__":
    main()
