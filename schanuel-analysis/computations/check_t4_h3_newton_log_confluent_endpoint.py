"""Exact checks for the Newton--log H3 endpoint audit."""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial, lcm
from pathlib import Path

from flint import fmpz_mat

from check_t4_h3_global_hermite_pade_staircase import EXPLICIT_6_6


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-NEWTON-LOG-CONFLUENT-ENDPOINT-AUDIT.md"


def jet_matrix(q: int, width: int, order: int) -> fmpz_mat:
    return fmpz_mat([
        [
            0 if h < r else factorial(h) // factorial(h - r) * node ** (h - r)
            for node in range(width)
            for r in range(q)
        ]
        for h in range(order)
    ])


def endpoint_denominator(q: int, width: int, order: int) -> int:
    old = jet_matrix(q, width, order)
    hnf, _ = old.transpose().hnf(transform=True)
    nonzero = [
        row
        for row in range(q * width)
        if any(hnf[row, column] for column in range(order))
    ]
    assert len(nonzero) == order
    basis = fmpz_mat([
        [hnf[row, column] for column in range(order)] for row in nonzero
    ])
    endpoint = fmpz_mat([[width**h] for h in range(order)])
    coordinates = basis.transpose().solve(endpoint)
    denominator = 1
    for row in range(order):
        denominator = lcm(denominator, int(coordinates[row, 0].denominator))
    return denominator


def top_determinantal_divisor(matrix: fmpz_mat, rank: int) -> int:
    smith = matrix.snf()
    product = 1
    for index in range(rank):
        product *= abs(int(smith[index, index]))
    return product


def truncated_convolution(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    size = len(left)
    result = [Fraction(0) for _ in range(size)]
    for i, a in enumerate(left):
        for j, b in enumerate(right[: size - i]):
            result[i + j] += a * b
    return result


def log_powers(order: int, count: int) -> list[list[Fraction]]:
    logarithm = [Fraction(0)] + [
        Fraction((-1) ** (degree - 1), degree) for degree in range(1, order)
    ]
    powers = [[Fraction(1)] + [Fraction(0) for _ in range(order - 1)]]
    for _ in range(1, count):
        powers.append(truncated_convolution(powers[-1], logarithm))
    return powers


def binomial_transform_certificate() -> list[list[int]]:
    q = width = 6
    endpoint_values = [
        (-1) ** (width - 1 - node) * comb(width, node)
        for node in range(width)
    ]
    transformed: list[list[int]] = []
    for derivative in range(q):
        values = [EXPLICIT_6_6[node * q + derivative] for node in range(width)]
        if derivative == 0:
            values = [
                values[node] - endpoint_values[node] for node in range(width)
            ]
        transformed.append([
            sum(values[node] * comb(node, degree) for node in range(degree, width))
            for degree in range(width)
        ])
    return transformed


def check_log_hermite_pade_identity() -> None:
    order = 15
    transformed = binomial_transform_certificate()
    assert transformed == [
        [0, 0, 0, -6, -9, -5],
        [0, 0, 18, 36, 22, 4],
        [0, -18, -45, -62, -48, -13],
        [6, 18, 27, 24, 12, 3],
        [0, 12, 30, 24, 6, 0],
        [6, 18, 19, 8, 1, 0],
    ]

    powers = log_powers(order, 6)
    series = [Fraction(0) for _ in range(order)]
    for derivative, polynomial in enumerate(transformed):
        padded = [Fraction(value) for value in polynomial]
        padded.extend(Fraction(0) for _ in range(order - len(padded)))
        contribution = truncated_convolution(padded, powers[derivative])
        series = [a + b for a, b in zip(series, contribution)]
    target = [Fraction(0) for _ in range(order)]
    target[6] = 1
    assert series == target

    # The inverse binomial transform recovers the original literal certificate.
    recovered: list[int] = []
    endpoint_values = [
        (-1) ** (5 - node) * comb(6, node) for node in range(6)
    ]
    for node in range(6):
        for derivative in range(6):
            value = sum(
                (-1) ** (degree - node)
                * comb(degree, node)
                * transformed[derivative][degree]
                for degree in range(node, 6)
            )
            if derivative == 0:
                value += endpoint_values[node]
            recovered.append(value)
    assert recovered == EXPLICIT_6_6


def check_determinantal_order_formula() -> None:
    for q in range(4, 9):
        for width in range(q, q + 3):
            order = width + q + 3
            old = jet_matrix(q, width, order)
            endpoint = fmpz_mat([[width**h] for h in range(order)])
            augmented = fmpz_mat(order, q * width + 1)
            for row in range(order):
                for column in range(q * width):
                    augmented[row, column] = old[row, column]
                augmented[row, q * width] = endpoint[row, 0]
            ratio = (
                top_determinantal_divisor(old, order)
                // top_determinantal_divisor(augmented, order)
            )
            assert ratio == endpoint_denominator(q, width, order) == 1


def check_extended_integral_range() -> None:
    for q in range(4, 21):
        for width in range(q, q + 3):
            order = width + q + 3
            assert endpoint_denominator(q, width, order) == 1


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "NEWTON_DERIVATIVE_LOG_CONVOLUTION:                  PROVED",
        "ENDPOINT_EQUALS_SINGLE_NEWTON_COEFFICIENT_MOD_OLD: PROVED",
        "INTEGER_ENDPOINT_IFF_INTEGER_LOG_HPADE_IDENTITY:   PROVED",
        "EXACT_ENDPOINT_ORDER_DETERMINANTAL_FORMULA:        PROVED",
        "EXACT_2ADIC_DENOMINATOR_VARIATIONAL_FORMULA:       PROVED",
        "H3_LITERAL_INTEGRAL_ABSORPTION_Q4_TO_Q20:          VERIFIED",
        "H3_6_6_15_LOG_HPADE_CERTIFICATE:                   PROVED",
        "ORDINARY_BHARGAVA_POINT_ORDERING_DIRECTLY_APPLIES: FALSE",
        "GENERAL_H3_INTEGRAL_ENDPOINT_THEOREM:              OPEN",
        "GENERAL_H3_SUBCRITICAL_CERTIFICATE_HEIGHT:         OPEN",
        "SCHANUEL_PROVED:                                   FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    require_markers()
    check_log_hermite_pade_identity()
    check_determinantal_order_formula()
    check_extended_integral_range()
    print("PASS: Newton-log endpoint duality and all audited H3 denominators are exact")


if __name__ == "__main__":
    main()
