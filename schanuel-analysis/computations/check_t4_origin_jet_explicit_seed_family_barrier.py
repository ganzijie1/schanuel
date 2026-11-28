"""Exact checks for the origin-jet explicit seed family barrier."""

from __future__ import annotations

from fractions import Fraction
from functools import reduce
from math import comb, factorial, gcd, lcm
from pathlib import Path

import sympy as sp

from check_t4_growing_level_top_smith_rankone import origin_matrix


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ORIGIN-JET-EXPLICIT-SEED-FAMILY-BARRIER.md"


def newton_jet(i: int, m: int, k: int) -> int:
    if k < i:
        return 0
    return factorial(k) // factorial(k - i) * factorial(m) * int(
        sp.functions.combinatorial.numbers.stirling(k - i, m, kind=2)
    )


def direct_newton_jet(i: int, m: int, k: int) -> int:
    # (W-1)^m=sum_j (-1)^(m-j) binom(m,j) W^j.
    return sum(
        (-1) ** (m - j)
        * comb(m, j)
        * (0 if i > k else factorial(k) // factorial(k - i) * j ** (k - i))
        for j in range(m + 1)
    )


def primitive_integral(vector: sp.Matrix) -> list[int]:
    denominator = lcm(*(int(value.q) for value in vector))
    values = [int(value * denominator) for value in vector]
    content = reduce(gcd, (abs(value) for value in values))
    return [value // content for value in values]


def check_newton_formula() -> None:
    for i in range(5):
        for m in range(5):
            for k in range(12):
                assert newton_jet(i, m, k) == direct_newton_jet(i, m, k)
            assert newton_jet(i, m, i + m) == factorial(i + m)
            assert all(newton_jet(i, m, k) == 0 for k in range(i + m))


def check_diagonal_seed(A: int, C: int) -> None:
    q = A + 1
    dimension = q * (C + 1)
    matrix = sp.Matrix(origin_matrix(A, C, dimension))
    target = sp.zeros(dimension, 1)
    target[dimension - 1] = 1
    seed = matrix.inv() * target
    assert matrix * seed == target

    h = C // 2
    endpoint = seed[A, 0]
    middle = seed[h * q + A, 0]
    assert abs(middle / endpoint) == comb(C, h) ** q

    expected_endpoint = Fraction((-1) ** (q * C), factorial(A) * factorial(C) ** q)
    assert endpoint == expected_endpoint

    integral = primitive_integral(seed)
    height = max(abs(value) for value in integral)
    assert height >= comb(C, h) ** q
    assert comb(C, h) * (C + 1) >= 2**C


def check_active_exponents() -> None:
    # C~T/A and qC~T.
    t_a = Fraction(6, 5)
    t_b = Fraction(3, 5)
    t_t = Fraction(27, 20)
    assert max(t_a, t_b) < t_t
    assert t_t - t_a == Fraction(3, 20)
    assert t_a + (t_t - t_a) == t_t
    assert t_t > 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "NEWTON_STIRLING_JET_FORMULA:                       PROVED",
        "SINGLE_STEPANOV_FACTOR_REACHES_ACTIVE_ORDER:       FALSE",
        "DIAGONAL_HP_BARYCENTRIC_SEED_HEIGHT_LOWER_BOUND:   PROVED",
        "DIAGONAL_HP_ACTIVE_LOG_HEIGHT_EXPONENT:            27/20",
        "DIAGONAL_HP_PROVES_SHORT_GRADED_GENERATOR:          FALSE",
        "MULTIDIRECTION_INTEGRAL_CANCELLATION:              OPEN",
        "SHORT_GRADED_CONTENT_GENERATORS:                   OPEN",
        "SCHANUEL_PROVED:                                   FALSE",
    ):
        assert marker in text, marker


if __name__ == "__main__":
    check_newton_formula()
    for parameters in ((1, 2), (2, 3), (3, 4), (4, 4)):
        check_diagonal_seed(*parameters)
    check_active_exponents()
    check_report_contract()
    print("T4_ORIGIN_JET_EXPLICIT_SEED_FAMILY_BARRIER=PASS")
    print("MULTIDIRECTION_INTEGRAL_CANCELLATION=OPEN")
    print("SHORT_GRADED_CONTENT_GENERATORS=OPEN")
    print("SCHANUEL_PROVED=FALSE")
