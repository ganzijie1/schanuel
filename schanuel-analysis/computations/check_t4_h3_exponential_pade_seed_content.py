"""Exact checks for the s=7,8 exponential-Pade integer seeds."""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial
from pathlib import Path

from check_t4_h3_newton_log_confluent_endpoint import endpoint_denominator


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-EXPONENTIAL-PADE-SEED-CONTENT-AUDIT.md"

SEED7 = [
    [0, -29682952539240, -74305522811520, -63722529060190, -21225681905330, -1768793469023, 112128869012],
    [29682952539240, 89245140544560, 116340259845810, 83279198637320, 30612100610175, 4156667956944, -36812789822],
    [-98141463420, -19152576643200, -47209027742520, -40988648150870, -14516889057210, -1665532316757, 5232409270],
    [1164957153360, 3674693383200, 5666198523930, 4913201833560, 2050738822785, 294568403160, -412346299],
    [8127598500, -541777052880, -1398055800240, -1211695200480, -395840479230, -32230578240, 19011702],
    [10463418000, 35155628640, 53414488800, 42651986400, 15805630800, 1876680720, -486480],
    [268844400, -2351808000, -7214076000, -6476184000, -1954665000, -71884800, 5400],
]

SEED8 = [
    [0, 1229779565176982820, 4153342872204656130, 4491411711105969650, 1625012474176484855, -62094537275557521, -120443208187442007, 1270387717390226],
    [-1229779565176982820, -4617347048878363800, -5129668657736993370, -826988984543025150, 1640860835084407685, 813475694294601303, 86484491406679786, -422848351532469],
    [-150885605914783740, 1240216266190301400, 4504669519155726690, 4802063967883766010, 1807904426184370185, 99647726910140451, -19819313389626898, 62324522751306],
    [-2651591928187582380, -9229860864090640620, -12084738470030299500, -7223283421541432700, -1851534925951373670, -132949097810461422, 1756359789172590, -5274889569006],
    [-4855502571020640, 202662166977018000, 629396828241877080, 660262670311141800, 267013321018050600, 28601062929608400, -29013237584100, 276960357060],
    [-82889574913479600, -288432305248374000, -376553581802571600, -223293216154050000, -56257515836613000, -3987145236702600, -12020924197800, -9024316200],
    [-26179507368000, 1871585418528000, 5718338344404000, 5956977945492000, 2374809350382000, 239367918862800, 962928792000, 169012800],
    [-418279751064000, -1455441666840000, -1884831329304000, -1089463522680000, -254941631820000, -13193525916000, -46007460000, -1404000],
]


def convolution(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    size = len(left)
    result = [Fraction(0) for _ in range(size)]
    for i, a in enumerate(left):
        for j, b in enumerate(right[: size - i]):
            result[i + j] += a * b
    return result


def seed_series(seed: list[list[int]], order: int) -> list[Fraction]:
    logarithm = [Fraction(0)] + [
        Fraction((-1) ** (degree - 1), degree)
        for degree in range(1, order)
    ]
    powers = [[Fraction(1)] + [Fraction(0) for _ in range(order - 1)]]
    for _ in range(1, len(seed)):
        powers.append(convolution(powers[-1], logarithm))
    result = [Fraction(0) for _ in range(order)]
    for derivative, polynomial in enumerate(seed):
        padded = [Fraction(value) for value in polynomial]
        padded.extend(Fraction(0) for _ in range(order - len(padded)))
        term = convolution(padded, powers[derivative])
        result = [a + b for a, b in zip(result, term)]
    return result


def check_seed(seed: list[list[int]], width: int, order: int) -> None:
    target = [Fraction(0) for _ in range(order)]
    target[width] = 1
    assert seed_series(seed, order) == target


def ordinary_coefficients(seed: list[list[int]], width: int) -> list[list[int]]:
    seed_width = len(seed)
    coefficients = [[0 for _ in range(seed_width)] for _ in range(width)]
    for node in range(width):
        coefficients[node][0] = (-1) ** (width - 1 - node) * comb(width, node)
        for derivative, polynomial in enumerate(seed):
            for offset, value in enumerate(polynomial):
                n = width - seed_width + offset
                if node <= n:
                    coefficients[node][derivative] += (
                        value * (-1) ** (n - node) * comb(n, node)
                    )
    return coefficients


def verify_ordinary(seed: list[list[int]], width: int, order: int) -> None:
    coefficients = ordinary_coefficients(seed, width)
    for power in range(order):
        value = 0
        for node, row in enumerate(coefficients):
            for derivative, coefficient in enumerate(row):
                if power >= derivative:
                    value += (
                        coefficient
                        * factorial(power)
                        // factorial(power - derivative)
                        * node ** (power - derivative)
                    )
        assert value == width**power


def check_propagation() -> None:
    for q in range(24, 42):
        seed = SEED7 if q <= 30 else SEED8
        seed_order = 40 if q <= 30 else 52
        for width in (q, q + 1, q + 4):
            assert width + seed_order - len(seed) >= width + q + 3
            verify_ordinary(seed, width, width + q + 3)


def check_orders() -> None:
    boundaries = {
        4: (14, 3), 5: (21, 9), 6: (32, 4), 7: (40, 2),
        8: (52, 15), 9: (65, 25), 10: (85, 7),
    }
    for width, (order, next_denominator) in boundaries.items():
        assert endpoint_denominator(width, width, order) == 1
        assert endpoint_denominator(width, width, order + 1) == next_denominator


def check_heights() -> None:
    expected = {
        7: (116340259845810, 4213298866542328),
        8: (12084738470030299500, 458546385424547178404),
    }
    for seed in (SEED7, SEED8):
        width = len(seed)
        height = max(abs(value) for row in seed for value in row)
        weighted = sum(
            abs(value) * 2**degree
            for row in seed for degree, value in enumerate(row)
        )
        assert (height, weighted) == expected[width]
        for target_width in range(width, width + 5):
            literal_l1 = sum(
                abs(value)
                for row in ordinary_coefficients(seed, target_width)
                for value in row
            )
            bound = 2**target_width - 1 + 2 ** (target_width - width) * weighted
            assert literal_l1 <= bound


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "EXPONENTIAL_CONFLUENT_PADE_EQUIVALENCE:              PROVED",
        "PERFECT_SYSTEM_RESIDUE_FORMULA:                      PROVED",
        "PERFECT_SYSTEM_IMPLIES_PRIMITIVE_INTEGER_SEED:       FALSE",
        "S7_ORDER40_INTEGER_SEED:                             PROVED",
        "S8_ORDER52_INTEGER_SEED:                             PROVED",
        "S7_S8_NEXT_ORDER_OBSTRUCTIONS:                       PROVED",
        "Q4_TO_Q41_ALL_M_INTEGER_LOG_HPADE_IDENTITY:          PROVED",
        "ALL_S_PRIMITIVE_CONTENT_FORMULA:                     OPEN",
        "SEED_LOG_HEIGHT_LITTLE_O_ACTIVE_ORDER:               OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    require_markers()
    check_seed(SEED7, 7, 40)
    check_seed(SEED8, 8, 52)
    check_orders()
    check_propagation()
    check_heights()
    print("PASS: exact s=7,8 seeds extend the ordinary-jet staircase through q=41")


if __name__ == "__main__":
    main()
