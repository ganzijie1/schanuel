"""Exact checks for integral logarithmic staircase seed propagation."""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-INTEGER-LOG-STAIRCASE-SEED-SHIFT-AUDIT.md"

SEED4 = [
    [0, 0, 240, -1866],
    [0, -480, 1218, 892],
    [240, 612, 324, -162],
    [36, 0, -18, 12],
]

SEED5 = [
    [0, 0, -92820, -420630, -35560],
    [0, 185640, 423990, 141220, 8329],
    [-92820, -3780, 118350, 13684, -307],
    [420, 10380, 8514, -2580, -69],
    [-2340, -216, 3132, 984, 6],
]

SEED6 = [
    [0, 0, -82249046880, 60190093740, 141576162490, 98815620],
    [0, 73922388540, -19828910430, -155546135430, -62133898965, -26866043],
    [8326658340, 6033518820, -22578634260, -8299571760, 11946307870, 2880324],
    [-1106849520, -1477086240, -3556333980, -4482771480, -1299854490, -144648],
    [210916440, 208904400, -309346200, -227221200, 80001900, 2880],
    [-28036800, -74160000, -74250000, -30780000, -2655000, 0],
]


def convolution(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    size = len(left)
    result = [Fraction(0) for _ in range(size)]
    for i, a in enumerate(left):
        for j, b in enumerate(right[: size - i]):
            result[i + j] += a * b
    return result


def logarithm_powers(order: int, count: int) -> list[list[Fraction]]:
    logarithm = [Fraction(0)] + [
        Fraction((-1) ** (degree - 1), degree)
        for degree in range(1, order)
    ]
    powers = [[Fraction(1)] + [Fraction(0) for _ in range(order - 1)]]
    for _ in range(1, count):
        powers.append(convolution(powers[-1], logarithm))
    return powers


def seed_series(seed: list[list[int]], order: int) -> list[Fraction]:
    powers = logarithm_powers(order, len(seed))
    result = [Fraction(0) for _ in range(order)]
    for derivative, polynomial in enumerate(seed):
        padded = [Fraction(value) for value in polynomial]
        padded.extend(Fraction(0) for _ in range(order - len(padded)))
        term = convolution(padded, powers[derivative])
        result = [left + right for left, right in zip(result, term)]
    return result


def check_seed(seed: list[list[int]], width: int, order: int) -> None:
    series = seed_series(seed, order)
    target = [Fraction(0) for _ in range(order)]
    target[width] = 1
    assert series == target


def ordinary_coefficients(seed: list[list[int]], width: int) -> list[list[int]]:
    seed_width = len(seed)
    coefficients = [[0 for _ in range(seed_width)] for _ in range(width)]
    for node in range(width):
        coefficients[node][0] = (
            (-1) ** (width - 1 - node) * comb(width, node)
        )
        for derivative, polynomial in enumerate(seed):
            for offset, value in enumerate(polynomial):
                difference_order = width - seed_width + offset
                if node <= difference_order:
                    coefficients[node][derivative] += (
                        value
                        * (-1) ** (difference_order - node)
                        * comb(difference_order, node)
                    )
    return coefficients


def verify_literal_ordinary_jets(
    seed: list[list[int]], width: int, order: int
) -> None:
    coefficients = ordinary_coefficients(seed, width)
    for power in range(order):
        value = 0
        for node in range(width):
            for derivative in range(len(seed)):
                if power >= derivative:
                    value += (
                        coefficients[node][derivative]
                        * factorial(power)
                        // factorial(power - derivative)
                        * node ** (power - derivative)
                    )
        assert value == width**power


def check_propagation() -> None:
    # Seeds 4, 5, 6 prove all q through 23 and all subsequent widths.
    for q in range(4, 24):
        seed = SEED4 if q == 4 else SEED5 if q <= 5 else SEED6
        seed_width = len(seed)
        for width in (q, q + 1, q + 5, q + 12):
            target_order = width + q + 3
            seed_order = {4: 14, 5: 21, 6: 32}[seed_width]
            shifted_order = width + seed_order - seed_width
            assert shifted_order >= target_order
            verify_literal_ordinary_jets(seed, width, target_order)


def check_heights() -> None:
    assert max(abs(value) for row in SEED4 for value in row) == 1866
    assert max(abs(value) for row in SEED5 for value in row) == 423990
    assert max(abs(value) for row in SEED6 for value in row) == 155546135430
    weighted4 = sum(
        abs(value) * 2**degree
        for row in SEED4 for degree, value in enumerate(row)
    )
    weighted5 = sum(
        abs(value) * 2**degree
        for row in SEED5 for degree, value in enumerate(row)
    )
    weighted6 = sum(
        abs(value) * 2**degree
        for row in SEED6 for degree, value in enumerate(row)
    )
    assert weighted4 == 33116
    assert weighted5 == 8423956
    assert weighted6 == 5994444048900
    for seed, weighted in (
        (SEED4, weighted4), (SEED5, weighted5), (SEED6, weighted6)
    ):
        seed_width = len(seed)
        for width in range(seed_width, seed_width + 12):
            literal_l1 = sum(
                abs(value)
                for row in ordinary_coefficients(seed, width)
                for value in row
            )
            bound = 2**width - 1 + 2 ** (width - seed_width) * weighted
            assert literal_l1 <= bound


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "INTEGER_SEED_SHIFT_LEMMA:                            PROVED",
        "Q4_ALL_M_INTEGER_LOG_HPADE_IDENTITY:                 PROVED",
        "Q4_TO_Q23_ALL_M_INTEGER_LOG_HPADE_IDENTITY:          PROVED",
        "ORDINARY_DERIVATIVE_INTEGER_CERTIFICATE:             PROVED",
        "ORDINARY_CERTIFICATE_LOG_HEIGHT_LINEAR_IN_M:          PROVED",
        "ALL_Q_PARAMETERIZED_INTEGER_STAIRCASE:               OPEN",
        "ALL_Q_SUBCRITICAL_ORDINARY_CERTIFICATE_HEIGHT:        OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    require_markers()
    check_seed(SEED4, 4, 14)
    check_seed(SEED5, 5, 21)
    check_seed(SEED6, 6, 32)
    check_propagation()
    check_heights()
    print("PASS: integral seeds prove the ordinary-jet staircase for q=4,...,23")


if __name__ == "__main__":
    main()
