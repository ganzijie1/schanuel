"""Exact checks for the central-binomial corner-weight target.

Default: s=2,...,12.  Pass --extended to include s=13,14.  Matrices are
discarded between values of s.  No LLL or floating-point solve is used.
"""

from __future__ import annotations

import sys
from math import comb, factorial
from pathlib import Path

from flint import fmpq_mat, fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-CORNER-WEIGHT-CENTRAL-BINOMIAL-TARGET.md"


def jet_matrix(s: int, order: int) -> fmpz_mat:
    return fmpz_mat(
        [
            [
                0
                if h < r
                else factorial(h) // factorial(h - r) * j ** (h - r)
                for j in range(s)
                for r in range(s)
            ]
            for h in range(order)
        ]
    )


def column(matrix: fmpz_mat, index: int) -> fmpz_mat:
    return fmpz_mat([[matrix[row, index]] for row in range(matrix.nrows())])


def weight_record(s: int):
    order = s * s // 2
    matrix = jet_matrix(s, order)
    inverse = (matrix * matrix.transpose()).inv()
    endpoint = fmpz_mat([[s**h] for h in range(order)])
    right = column(matrix, s * s - 1)
    left = column(matrix, s - 1)
    right_weight = (right.transpose() * inverse * fmpq_mat(endpoint))[0, 0]
    left_weight = (left.transpose() * inverse * fmpq_mat(endpoint))[0, 0]
    even_raw = right_weight + (-1) ** (s - 1) * left_weight
    odd_raw = right_weight - (-1) ** (s - 1) * left_weight
    assert right_weight == (even_raw + odd_raw) / 2
    return right_weight, even_raw, odd_raw


def check_central_binomial(extended: bool) -> None:
    maximum = 14 if extended else 12
    for s in range(2, maximum + 1):
        weight, even_raw, odd_raw = weight_record(s)
        central = comb(s, s // 2)
        assert weight > 0
        assert central * weight >= 1
        if s >= 3:
            # These raw quantities are one half of the canonically normalized
            # even/odd block pairings W_+, W_- in the report.
            assert central * even_raw >= 1
            assert central * odd_raw >= 1
        print(
            f"s={s} Cw={float(central * weight):.12f} "
            f"CevenRaw={float(central * even_raw):.12f} "
            f"CoddRaw={float(central * odd_raw):.12f}"
        )


def normalized_shift_matrix(order: int, width: int, shift: int) -> fmpq_mat:
    return fmpq_mat(
        [
            [
                0
                if h < r
                else rational(shift ** (h - r), factorial(h - r))
                for r in range(width)
            ]
            for h in range(order)
        ]
    )


def rational(num: int, den: int = 1):
    value = fmpq_mat([[num]])[0, 0]
    return value / den


def check_controllability_normalization() -> None:
    for s in range(2, 7):
        order = s * s // 2
        integer_matrix = jet_matrix(s, order)
        normalized = fmpq_mat(
            [
                [
                    rational(int(integer_matrix[h, col]), factorial(h))
                    for col in range(s * s)
                ]
                for h in range(order)
            ]
        )
        blocks = [normalized_shift_matrix(order, s, j) for j in range(s)]
        assembled = fmpq_mat(
            [
                [blocks[col // s][row, col % s] for col in range(s * s)]
                for row in range(order)
            ]
        )
        assert normalized == assembled

        endpoint = fmpq_mat([[rational(s**h, factorial(h))] for h in range(order)])
        shift_endpoint = normalized_shift_matrix(order, 1, s)
        assert endpoint == shift_endpoint


def corner_weight(s: int, order: int):
    matrix = jet_matrix(s, order)
    gram = matrix * matrix.transpose()
    endpoint = fmpz_mat([[s**h] for h in range(order)])
    corner = column(matrix, s * s - 1)
    return (corner.transpose() * gram.inv() * fmpq_mat(endpoint))[0, 0]


def check_orthogonal_increment() -> None:
    # Verify the exact Gram-Schmidt/Riesz increment formula at representative
    # values.  It also records that increments need not be positive.
    saw_negative_increment = False
    for s in range(4, 9):
        previous = corner_weight(s, s - 1)
        assert previous == 0
        for order in range(s - 1, s * s // 2):
            matrix = jet_matrix(s, order)
            gram_inverse = (matrix * matrix.transpose()).inv()
            next_row = fmpz_mat(
                [[factorial(order) // factorial(order - r) * j ** (order - r)
                  if order >= r else 0
                  for j in range(s) for r in range(s)]]
            )
            cross = matrix * next_row.transpose()
            residual = fmpq_mat(next_row.transpose()) - (
                matrix.transpose() * gram_inverse * fmpq_mat(cross)
            )
            residual_norm = (residual.transpose() * residual)[0, 0]
            endpoint = fmpz_mat([[s**h] for h in range(order)])
            extrapolation_residual = rational(s**order) - (
                cross.transpose() * gram_inverse * fmpq_mat(endpoint)
            )[0, 0]
            increment = (
                extrapolation_residual * residual[s * s - 1, 0] / residual_norm
            )
            current = corner_weight(s, order + 1)
            assert current - previous == increment
            if increment < 0:
                saw_negative_increment = True
            previous = current
    assert saw_negative_increment


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "CENTRAL_BINOMIAL_LOWER_BOUND_S2_TO_S14:             EXACT_VERIFIED",
        "REFLECTION_BLOCK_LOWER_BOUNDS_S3_TO_S14:            EXACT_VERIFIED",
        "CONTROLLABILITY_GRAMIAN_NORMAL_FORM:                PROVED",
        "SOBOLEV_ORTHOGONAL_INCREMENT_FORMULA:               PROVED",
        "CENTRAL_BINOMIAL_LOWER_BOUND_ALL_S:                  OPEN",
        "LOG_RECIPROCAL_WEIGHT_o_S2:                         OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    extended = "--extended" in sys.argv[1:]
    check_central_binomial(extended)
    check_controllability_normalization()
    check_orthogonal_increment()
    check_report_contract()
    print("PASS: central-binomial corner-weight target audit")
    print(f"EXTENDED_S14={extended}")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
