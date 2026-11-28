"""Exact audit of the endpoint corner extrapolation weight.

The active half-quadratic weights are checked one s at a time.  The script
also certifies two obstructions to a naive total-positivity proof: an
unreorientable 2-minor sign cycle and a negative weight at another degree.
"""

from __future__ import annotations

from itertools import combinations
from math import factorial
from pathlib import Path

from flint import fmpq_mat, fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-CORNER-WEIGHT-SIGN-RANGE-AUDIT.md"

EXPECTED = {
    2: 0.600000000000,
    3: 0.686217008798,
    4: 0.435864464904,
    5: 0.173319991416,
    6: 0.116872082275,
    7: 0.052875327075,
    8: 0.034880464689,
    9: 0.012512669774,
    10: 0.006537413006,
    11: 0.002817829851,
    12: 0.001638888418,
}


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


def corner_weight(s: int, order: int):
    matrix = jet_matrix(s, order)
    gram = matrix * matrix.transpose()
    assert gram.rank() == order
    endpoint = fmpz_mat([[s**h] for h in range(order)])
    corner = fmpz_mat([[matrix[h, s * s - 1]] for h in range(order)])
    return (corner.transpose() * gram.inv() * fmpq_mat(endpoint))[0, 0]


def check_active_weights() -> None:
    previous = None
    for s in range(2, 13):
        weight = corner_weight(s, s * s // 2)
        assert weight > 0
        if s in (2, 3):
            assert 2 * weight > 1
        else:
            assert 2 * weight < 1
        if previous is not None and s >= 4:
            assert weight < previous
        previous = weight
        assert round(float(weight), 12) == EXPECTED[s]
        print(f"s={s} corner_weight={float(weight):.12f}")

    weight_2 = corner_weight(2, 2)
    weight_3 = corner_weight(3, 4)
    assert (int(weight_2.numerator), int(weight_2.denominator)) == (3, 5)
    assert (int(weight_3.numerator), int(weight_3.denominator)) == (234, 341)


def check_confluent_sign_cycle() -> None:
    # In the centered Taylor basis p_k=(x-s)^k/k!, after multiplying row k
    # and derivative column r by their forced parity signs, the s=2 block is
    # C[k;(j,r)]=(s-j)^(k-r)/(k-r)! for k>=r.  Its four columns are below.
    columns = {
        (0, 0): (1, 2),
        (0, 1): (0, 1),
        (1, 0): (1, 1),
        (1, 1): (0, 1),
    }

    def minor(left, right):
        a, b = columns[left]
        c, d = columns[right]
        return a * d - b * c

    cycle = (
        minor((0, 0), (0, 1)),
        minor((0, 0), (1, 1)),
        minor((0, 1), (1, 0)),
        minor((1, 0), (1, 1)),
    )
    assert cycle == (1, 1, -1, 1)
    assert cycle[0] * cycle[1] * cycle[2] * cycle[3] == -1

    # Every column occurs twice in this product, and the same row pair occurs
    # four times.  Hence its negative sign survives every independent row or
    # column sign change: diagonal reorientation cannot make all minors TN.


def check_signed_cauchy_binet() -> None:
    s = 3
    order = s * s // 2
    matrix = jet_matrix(s, order)
    endpoint = [s**h for h in range(order)]
    corner_index = s * s - 1
    positive = negative = zero = 0
    signed_sum = 0

    for rest in combinations(range(corner_index), order - 1):
        indices = list(rest) + [corner_index]
        square = fmpz_mat(
            [[matrix[row, col] for col in indices] for row in range(order)]
        )
        determinant = int(square.det())
        replaced = fmpz_mat(
            [
                [
                    endpoint[row]
                    if col == order - 1
                    else matrix[row, indices[col]]
                    for col in range(order)
                ]
                for row in range(order)
            ]
        )
        term = determinant * int(replaced.det())
        signed_sum += term
        if term > 0:
            positive += 1
        elif term < 0:
            negative += 1
        else:
            zero += 1

    gram_determinant = int((matrix * matrix.transpose()).det())
    weight = corner_weight(s, order)
    assert (positive, negative, zero) == (39, 1, 16)
    assert signed_sum == 16848 == gram_determinant * weight


def check_degree_counterexample() -> None:
    # Same nodes and derivatives as the active problem, but a different
    # polynomial truncation.  This disproves any sign theorem using only the
    # confluent Chebyshev incidence pattern.
    negative = corner_weight(6, 7)
    assert (int(negative.numerator), int(negative.denominator)) == (
        -88720148018716452720,
        12671009216467126204337,
    )
    assert negative < 0


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "ACTIVE_CORNER_WEIGHT_POSITIVE_S2_TO_S12:            EXACT",
        "ACTIVE_CORNER_WEIGHT_LT_HALF_S4_TO_S12:             EXACT",
        "ACTIVE_CORNER_WEIGHT_LT_HALF_S2_TO_S3:              FALSE",
        "DIAGONAL_REORIENTATION_TO_TOTAL_NONNEGATIVITY:      IMPOSSIBLE",
        "CHEBYSHEV_INCIDENCE_ALONE_IMPLIES_POSITIVE_WEIGHT:  FALSE",
        "ALL_S_ACTIVE_SIGN_AND_RANGE:                        OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    check_active_weights()
    check_confluent_sign_cycle()
    check_signed_cauchy_binet()
    check_degree_counterexample()
    check_report_contract()
    print("PASS: exact corner-weight sign/range audit")
    print("Naive confluent total positivity is exactly ruled out")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
