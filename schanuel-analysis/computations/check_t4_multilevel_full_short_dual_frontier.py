"""Checks the multilevel short-dual frontier and deletion budgets."""

from __future__ import annotations

from math import floor, log, prod
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MULTILEVEL-FULL-SHORT-DUAL-FRONTIER-AUDIT.md"


def falling(a: int, i: int) -> int:
    return prod(a - q for q in range(i))


def row(m: int, b_degree: int, a: int, k: int = 0) -> list[int]:
    return [
        falling(a, i) * j ** (a - i + k) if i <= a else 0
        for j in range(b_degree + 1)
        for i in range(m)
    ]


def matrix_for_rows(
    m: int,
    b_degree: int,
    t: int,
    pairs: list[tuple[int, int]],
) -> sp.Matrix:
    return sp.Matrix(
        [row(m, b_degree, h) for h in range(t)]
        + [row(m, b_degree, a, k) for k, a in pairs]
    )


def wronskian_criterion(
    m: int,
    b_degree: int,
    t: int,
    r: int,
    k_max: int,
) -> bool:
    if not (t >= r and m >= k_max + 1 and b_degree >= k_max):
        return False
    return all(
        (t - 1) + (s - 1) * (r - 1) - s * (s - 1) // 2
        < (m - s + 1) * (b_degree - k_max + s)
        for s in range(1, k_max + 2)
    )


def numerator_log_bound(m: int, b_degree: int, a: int, k: int) -> float:
    return (
        0.5 * log(m * (b_degree + 1))
        + a * log(max(a, 1))
        + (a + k) * log(b_degree)
    )


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "CERTIFIED_SHORT_DUAL_FRONTIER:                     k_LE_T_OVER_M__a_LE_T_OVER_k_LOG_T",
        "ACTIVE_FRONTIER_DIRECTION_COUNT:                   Theta(T)",
        "ACTIVE_CERTIFIED_NEGATIVE_SLOPE_MASS_LOWER:        Omega(T^2/log_T)",
        "GROWING_K_FRONTIER_INDEPENDENCE:                   PROVED_BY_WRONSKIAN_ENVELOPE",
        "DELETE_ONLY_LEVEL1_m_OVER_LOGN:                    INSUFFICIENT",
        "FULL_FRONTIER_COMPLETE_SMITH_CHARGE:               NOT_UPPER_BOUNDED",
        "FULL_FRONTIER_EXACT_BULK_DETERMINANT:              NOT_PROVED_GRAM_ANGLES_MISSING",
        "RECTANGLE_VERSUS_STAIRCASE:                        MUST_NOT_BE_CONFLATED",
        "SCHANUEL_PROVED:                                   FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def check_finite_shortness_frontier() -> None:
    # Large active-shaped numerical parameters.  The test uses the explicit
    # Chebyshev/PNT main term, not an infeasible enumeration of huge primes.
    n_scale = 10**20
    m = floor(n_scale ** 1.2)
    b_degree = floor(n_scale ** 0.6)
    t = floor(n_scale ** 1.35)
    epsilon_k = 0.02
    epsilon_a = 0.002
    k_max = max(1, floor(epsilon_k * t / m))

    direction_count = 0
    for k in range(1, k_max + 1):
        a_max = floor(epsilon_a * t / (k * log(t)))
        assert a_max > 0
        # The bound is monotone at this scale, so checking the two endpoints
        # audits the whole interval without iterating over astronomically many a.
        for a in (0, a_max - 1):
            height = numerator_log_bound(m, b_degree, a, k)
            prime_main_term = (t - a) / k - m
            assert k * m <= epsilon_k * t
            assert height <= 0.02 * t / k
            assert prime_main_term - height >= 0.9 * t / k
        direction_count += a_max
    assert direction_count > 0


def check_exact_staircase_independence() -> None:
    m, b_degree, t, k_max = 8, 10, 10, 3
    lengths = [4, 2, 1]
    envelope_r = max(lengths)
    assert wronskian_criterion(m, b_degree, t, envelope_r, k_max)

    rectangle = [(k, a) for k in range(1, k_max + 1) for a in range(envelope_r)]
    staircase = [(k, a) for k, length in enumerate(lengths, start=1) for a in range(length)]
    rectangle_matrix = matrix_for_rows(m, b_degree, t, rectangle)
    staircase_matrix = matrix_for_rows(m, b_degree, t, staircase)
    assert rectangle_matrix.rank() == rectangle_matrix.rows
    assert staircase_matrix.rank() == staircase_matrix.rows


def check_harmonic_counts_and_mass() -> None:
    t = 10**9
    log_t = log(t)
    k_max = 10**4
    safety = 0.05
    lengths = [floor(safety * t / (k * log_t)) for k in range(1, k_max + 1)]
    direction_count = sum(lengths)
    harmonic_prediction = safety * t * log(k_max) / log_t
    assert 0.8 * harmonic_prediction < direction_count < 1.2 * harmonic_prediction

    slope_mass = sum(length * t / k for k, length in enumerate(lengths, start=1))
    mass_scale = safety * t * t / log_t
    assert 1.4 * mass_scale < slope_mass < 1.8 * mass_scale


def check_one_level_deletion_is_insufficient() -> None:
    # Exponent comparisons; logarithms do not alter these strict powers.
    m_exp = sp.Rational(6, 5)
    t_exp = sp.Rational(27, 20)
    first_frontier_exp = t_exp
    one_level_delete_exp = m_exp
    assert first_frontier_exp > one_level_delete_exp

    removed_mass_exp = m_exp + t_exp
    full_mass_exp = 2 * t_exp
    assert removed_mass_exp < full_mass_exp


def check_active_budgets_and_growing_k() -> None:
    m_exp = sp.Rational(6, 5)
    b_exp = sp.Rational(3, 5)
    t_exp = sp.Rational(27, 20)
    rank_exp = m_exp + b_exp
    prime_k_exp = t_exp - m_exp
    envelope_r_exp = t_exp
    rectangle_rows_exp = prime_k_exp + envelope_r_exp
    wronskian_capacity_exp = rank_exp

    assert prime_k_exp == sp.Rational(3, 20)
    assert rectangle_rows_exp == sp.Rational(3, 2)
    assert rectangle_rows_exp < wronskian_capacity_exp
    assert t_exp < rank_exp

    full_mass_exp = 2 * t_exp
    total_covolume_exp = sp.Rational(27, 10)
    assert full_mass_exp == total_covolume_exp
    average_mass_exp = full_mass_exp - rank_exp
    assert average_mass_exp == sp.Rational(9, 10) < 1


def main() -> None:
    require_markers()
    check_finite_shortness_frontier()
    check_exact_staircase_independence()
    check_harmonic_counts_and_mass()
    check_one_level_deletion_is_insufficient()
    check_active_budgets_and_growing_k()
    print("PASS: multilevel full short-dual frontier and budgets verified")


if __name__ == "__main__":
    main()
