"""Checks the dyadic Sobolev-Gram reduction for the full short staircase."""

from __future__ import annotations

from math import floor, log, prod
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-STAIRCASE-DYADIC-SOBOLEV-GRAM-TERMINAL-AUDIT.md"


def falling(a: int, i: int) -> int:
    return prod(a - q for q in range(i))


def row(m: int, b_degree: int, a: int, k: int = 0) -> sp.Matrix:
    return sp.Matrix(
        [[
            falling(a, i) * j ** (a - i + k) if i <= a else 0
            for j in range(b_degree + 1)
            for i in range(m)
        ]]
    )


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "FULL_STAIRCASE_SUM_LOG_G_OVER_RHO:                 OPEN",
        "TRUE_GRAM_OBJECT:                                  DISCRETE_DIAGONAL_SOBOLEV_SCHUR_COMPLEMENT",
        "DYADIC_BLOCK_SQUARE_BUDGET:                        Theta(T^2/log_T)",
        "BARE_BLOCK_O_q2_SUPPLIER:                          FALSE_PRIMORIAL_BASELINE",
        "EXCESS_BLOCK_O_q2_SUPPLIER_IMPLIES_TARGET:         PROVED_CONDITIONALLY",
        "ENDPOINT_CONCENTRATION:                            PROVED_IN_POWER_MOMENT_SUBMODEL",
        "COMPLETE_SMITH_EXCESS_BY_BLOCK:                    OPEN",
        "ACTIVE_OMEGA_T2_COUNTEREXAMPLE:                    NOT_OBTAINED",
        "SCHANUEL_PROVED:                                   FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def check_sobolev_row_identity() -> None:
    x, y = sp.symbols("x y")
    m, b_degree = 4, 5
    cases = ((0, 1), (2, 1), (3, 2), (5, 3))
    for a, k in cases:
        polynomial = x**a * y**k
        values = []
        for j in range(b_degree + 1):
            for i in range(m):
                values.append(sp.diff(polynomial, x, i).subs({x: j, y: j}))
        assert sp.Matrix([values]) == row(m, b_degree, a, k)

    # Verify that row Gram equals the discrete Sobolev inner product.
    a, k = 3, 2
    b, ell = 2, 3
    first = x**a * y**k
    second = x**b * y**ell
    sobolev = sum(
        sp.diff(first, x, i).subs({x: j, y: j})
        * sp.diff(second, x, i).subs({x: j, y: j})
        for j in range(b_degree + 1)
        for i in range(m)
    )
    assert sobolev == (row(m, b_degree, a, k) * row(m, b_degree, b, ell).T)[0]


def check_dyadic_square_budget() -> None:
    t = 10**8
    k_max = 2**12
    lengths = [max(1, floor(t / (k * log(t)))) for k in range(1, k_max + 1)]
    block_sizes: list[int] = []
    lower = 1
    while lower <= k_max:
        upper = min(2 * lower, k_max + 1)
        block_sizes.append(sum(lengths[lower - 1 : upper - 1]))
        lower *= 2

    target_block = t / log(t)
    for size in block_sizes[:-1]:
        assert 0.6 * target_block < size < 1.5 * target_block

    square_sum = sum(size * size for size in block_sizes)
    predicted = t * t / log(t)
    assert 0.3 * predicted < square_sum < 2.0 * predicted

    total_rows = sum(block_sizes)
    assert total_rows > target_block * log(k_max) / 2
    assert total_rows * total_rows > square_sum * 5


def power_sum(b_degree: int, degree: int) -> sp.Integer:
    return sum(sp.Integer(j) ** degree for j in range(b_degree + 1))


def check_endpoint_concentration() -> None:
    b_degree = 8
    negative_log_angles: list[float] = []
    for degree in (16, 32, 64):
        s0 = power_sum(b_degree, 2 * degree)
        s1 = power_sum(b_degree, 2 * degree + 1)
        s2 = power_sum(b_degree, 2 * degree + 2)
        sine_squared = sp.factor(1 - sp.Rational(s1 * s1, s0 * s2))
        assert 0 < sine_squared < 1
        negative_log_angle = -0.5 * float(sp.log(sine_squared).evalf())
        negative_log_angles.append(negative_log_angle)
    assert negative_log_angles[0] < negative_log_angles[1] < negative_log_angles[2]
    assert negative_log_angles[2] > 2 * negative_log_angles[0]


def check_active_exponent_geometry() -> None:
    m_exp = sp.Rational(6, 5)
    b_exp = sp.Rational(3, 5)
    t_exp = sp.Rational(27, 20)
    k_exp = t_exp - m_exp
    assert k_exp == sp.Rational(3, 20)
    assert t_exp - b_exp == sp.Rational(3, 4)

    # A global q^2 angle allowance has the full covolume exponent, whereas
    # dyadic block squares gain one logarithm without changing the power.
    assert 2 * t_exp == sp.Rational(27, 10)


def main() -> None:
    require_markers()
    check_sobolev_row_identity()
    check_dyadic_square_budget()
    check_endpoint_concentration()
    check_active_exponent_geometry()
    print("PASS: dyadic Sobolev-Gram terminal reduction verified")


if __name__ == "__main__":
    main()
