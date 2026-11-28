"""Exact endpoint phases for the explicit dual family P_K e_i.

For A with full row rank, P_K=I-A^t(AA^t)^(-1)A.  Every P_K e_i lies
in (ker_Z A)^*.  The checker computes its exact squared norm and endpoint
character, then reports the strongest resulting affine-height lower bound.
"""

from __future__ import annotations

import argparse
from math import factorial, log

from flint import fmpq, fmpq_mat, fmpz_mat


EXPECTED = {
    2: (-0.165219480, -0.338506275, (0, 1)),
    3: (-0.070762031, -0.192830063, (2, 2)),
    4: (0.062966959, -0.023676438, (3, 3)),
    5: (0.066962016, 0.002584500, (4, 4)),
    6: (0.102016958, 0.052245861, (5, 5)),
    7: (0.089443745, 0.049731293, (6, 6)),
    8: (0.107581796, 0.075090522, (7, 7)),
    9: (0.108508573, 0.081382344, (8, 8)),
    10: (0.117249841, 0.094223990, (9, 9)),
}

EXPECTED_EXTENDED_CORNER = {
    11: (-0.167998288, -0.048527176, 0.119471113),
    12: (-0.169617193, -0.044539841, 0.125077353),
    13: (-0.167249589, -0.042050269, 0.125199320),
    14: (-0.167076113, -0.038790969, 0.128285144),
}


def jet_matrix(s: int) -> fmpz_mat:
    order = s * s // 2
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


def log_positive_rational(value: fmpq) -> float:
    assert value > 0
    return log(int(value.numerator)) - log(int(value.denominator))


def distance_to_integer(value: fmpq) -> fmpq:
    denominator = int(value.denominator)
    residue = int(value.numerator) % denominator
    return fmpq(min(residue, denominator - residue), denominator)


def scan(s: int) -> tuple[int, int, float, float, tuple[int, int]]:
    matrix = jet_matrix(s)
    order = matrix.nrows()
    size = matrix.ncols()
    endpoint = fmpq_mat([[s**h] for h in range(order)])
    gram_inverse = fmpq_mat(matrix * matrix.transpose()).inv()
    endpoint_solution = gram_inverse * endpoint

    nonzero_phase = 0
    best_exponent = float("-inf")
    best_height_exponent = float("-inf")
    best_coordinate = (-1, -1)
    for coordinate in range(size):
        column = fmpq_mat(
            [[matrix[row, coordinate]] for row in range(order)]
        )
        leverage = (column.transpose() * gram_inverse * column)[0, 0]
        norm_squared = fmpq(1) - leverage
        assert norm_squared >= 0
        if norm_squared == 0:
            continue
        phase = distance_to_integer(
            (column.transpose() * endpoint_solution)[0, 0]
        )
        if phase == 0:
            continue
        nonzero_phase += 1
        exponent = (
            log_positive_rational(phase)
            - 0.5 * log_positive_rational(norm_squared)
        ) / (s * s)
        if exponent > best_exponent:
            best_exponent = exponent
            best_height_exponent = exponent - log(s) / (s * s)
            best_coordinate = divmod(coordinate, s)

    return size, nonzero_phase, best_exponent, best_height_exponent, best_coordinate


def corner_record(s: int) -> tuple[float, float, float, int, int, float, int]:
    """Return logs for P_K e_(s-1,s-1), plus exact phase denominator sizes."""
    matrix = jet_matrix(s)
    order = matrix.nrows()
    coordinate = s * s - 1
    endpoint = fmpq_mat([[s**h] for h in range(order)])
    gram_inverse = fmpq_mat(matrix * matrix.transpose()).inv()
    column = fmpq_mat([[matrix[row, coordinate]] for row in range(order)])
    norm_squared = fmpq(1) - (
        column.transpose() * gram_inverse * column
    )[0, 0]
    weight = (column.transpose() * gram_inverse * endpoint)[0, 0]
    phase = distance_to_integer(weight)
    assert norm_squared > 0 and phase > 0
    if s >= 4:
        assert 0 < weight < fmpq(1, 2)
        assert phase == weight
    norm_exponent = 0.5 * log_positive_rational(norm_squared) / (s * s)
    phase_exponent = log_positive_rational(phase) / (s * s)
    ratio_exponent = phase_exponent - norm_exponent
    return (
        norm_exponent,
        phase_exponent,
        ratio_exponent,
        len(str(int(phase.numerator))),
        len(str(int(phase.denominator))),
        float(weight),
        int(weight.numerator) // int(weight.denominator),
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--extended", action="store_true")
    arguments = parser.parse_args()
    print("s coordinates nonzero_phase best_log_ratio_s2 best_height_lb_s2 coordinate")
    corner_stop = 15 if arguments.extended else 11
    for s in range(2, corner_stop):
        size, count, exponent, height_exponent, coordinate = scan(s)
        expected = EXPECTED[s]
        assert round(exponent, 9) == expected[0]
        assert round(height_exponent, 9) == expected[1]
        assert coordinate == expected[2]
        assert count == size
        print(
            s,
            size,
            count,
            f"{exponent:.9f}",
            f"{height_exponent:.9f}",
            coordinate,
        )
    print("s corner_log_norm_s2 corner_log_phase_s2 corner_log_ratio_s2 phase_digits weight floor")
    for s in range(2, 11):
        (
            norm_exp,
            phase_exp,
            ratio_exp,
            num_digits,
            den_digits,
            weight,
            weight_floor,
        ) = corner_record(s)
        if s in EXPECTED_EXTENDED_CORNER:
            expected = EXPECTED_EXTENDED_CORNER[s]
            assert round(norm_exp, 9) == expected[0]
            assert round(phase_exp, 9) == expected[1]
            assert round(ratio_exp, 9) == expected[2]
        print(
            s,
            f"{norm_exp:.9f}",
            f"{phase_exp:.9f}",
            f"{ratio_exp:.9f}",
            f"{num_digits}/{den_digits}",
            f"{weight:.9g}",
            weight_floor,
        )
    report = (
        __import__("pathlib").Path(__file__).resolve().parents[1]
        / "T4-H3-EXPLICIT-CORNER-DUAL-CHRISTOFFEL-PHASE.md"
    ).read_text(encoding="utf-8")
    for marker in (
        "CORNER_DUAL_MEMBERSHIP_ALL_S:                       PROVED",
        "CORNER_IS_BEST_COORDINATE_S4_TO_S10:                EXACT_VERIFIED",
        "CORNER_PHASE_EQUALS_WEIGHT_S4_TO_S10:               EXACT_VERIFIED",
        "FINITE_S_CORNER_HEIGHT_LOWER_BOUND_S5_TO_S10:       PROVED",
        "ASYMPTOTIC_POSITIVE_CORNER_GAP:                     NOT_PROVED",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in report
    print("PASS: exact coordinate-projector endpoint phase scan")


if __name__ == "__main__":
    main()
