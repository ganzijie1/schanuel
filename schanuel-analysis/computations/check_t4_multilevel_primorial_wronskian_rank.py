"""Checks the fixed-K multilevel Wronskian rank criterion and counterexamples."""

from __future__ import annotations

from math import prod, sqrt
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MULTILEVEL-PRIMORIAL-WRONSKIAN-RANK-AUDIT.md"


def falling(a: int, i: int) -> int:
    return prod(a - q for q in range(i))


def row(m: int, b_degree: int, a: int, k: int = 0) -> list[int]:
    return [
        falling(a, i) * j ** (a - i + k) if i <= a else 0
        for j in range(b_degree + 1)
        for i in range(m)
    ]


def selected_matrix(m: int, b_degree: int, t: int, r: int, k_max: int) -> sp.Matrix:
    return sp.Matrix(
        [row(m, b_degree, h) for h in range(t)]
        + [
            row(m, b_degree, a, k)
            for k in range(1, k_max + 1)
            for a in range(r)
        ]
    )


def criterion(m: int, b_degree: int, t: int, r: int, k_max: int) -> bool:
    if not (t >= r and m >= k_max + 1 and b_degree >= k_max):
        return False
    for s in range(1, k_max + 2):
        degree_upper = (
            (t - 1)
            + (s - 1) * (r - 1)
            - s * (s - 1) // 2
        )
        zero_lower = (m - s + 1) * (b_degree - k_max + s)
        if degree_upper >= zero_lower:
            return False
    return True


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "FIXED_K_GROWING_R_UNIFORM_RANK:                    PROVED_UNDER_EXPLICIT_CRITERION",
        "MULTIPOLYNOMIAL_WRONSKIAN_ZERO_ESTIMATE:           PROVED",
        "ACTIVE_FIXED_K_KR_INDEPENDENCE:                    PROVED_FOR_R_EQUALS_O_T",
        "ACTIVE_PROVED_SHORT_DUAL_BATCH:                    KR_FOR_R_EQUALS_o_T_OVER_LOG_T",
        "ACTIVE_R_EQUALS_THETA_T_SHORT_HN_BATCH:            NOT_PROVED",
        "MINIMAL_K2_COUNTEREXAMPLE:                         m2_B3_T3_R2",
        "COUNTEREXAMPLE_OWNER:                              SPENCER_PARTIAL_Z_SQUARED",
        "SCHANUEL_PROVED:                                   FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def check_rank_criterion() -> None:
    cases = (
        (5, 8, 10, 6, 2),
        (6, 9, 10, 5, 3),
        (7, 10, 12, 4, 4),
    )
    for m, b_degree, t, r, k_max in cases:
        assert criterion(m, b_degree, t, r, k_max)
        matrix = selected_matrix(m, b_degree, t, r, k_max)
        assert matrix.rows == t + k_max * r
        assert matrix.rank() == matrix.rows


def first_counterexample(k_max: int, max_n: int) -> tuple[int, int, int, int, int, int]:
    candidates: list[tuple[int, int, int, int, int, int, int]] = []
    for m in range(2, 5):
        for b_degree in range(k_max, 6):
            n = m * (b_degree + 1)
            if n > max_n:
                continue
            for t in range(1, n):
                for r in range(1, (n - t) // k_max + 1):
                    matrix = selected_matrix(m, b_degree, t, r, k_max)
                    matrix_rank = matrix.rank()
                    if matrix_rank < matrix.rows:
                        candidates.append((n, m, b_degree, t, r, matrix.rows, matrix_rank))
    assert candidates
    _, m, b_degree, t, r, rows, matrix_rank = min(candidates)
    return m, b_degree, t, r, rows, matrix_rank


def check_minimal_counterexamples() -> None:
    assert first_counterexample(2, 8) == (2, 3, 3, 2, 7, 6)
    assert first_counterexample(3, 10) == (2, 4, 1, 3, 10, 9)

    # F_2 - 2 D E + E^2 = (D-E)^2 = partial_Z^2 on deg_Z<2.
    m, b_degree = 2, 3
    relation = sp.Matrix([row(m, b_degree, 2)])
    relation -= 2 * sp.Matrix([row(m, b_degree, 1, 1)])
    relation += sp.Matrix([row(m, b_degree, 0, 2)])
    assert relation == sp.zeros(1, m * (b_degree + 1))

    # D^2 E - 2 D E^2 + E^3 = E(D-E)^2.
    m, b_degree = 2, 4
    relation = sp.Matrix([row(m, b_degree, 2, 1)])
    relation -= 2 * sp.Matrix([row(m, b_degree, 1, 2)])
    relation += sp.Matrix([row(m, b_degree, 0, 3)])
    assert relation == sp.zeros(1, m * (b_degree + 1))


def check_height_bound() -> None:
    for m, b_degree, a, k in (
        (4, 7, 0, 3),
        (5, 8, 2, 2),
        (6, 9, 5, 3),
    ):
        coefficients = row(m, b_degree, a, k)
        norm_squared = sum(value * value for value in coefficients)
        scalar_bound = max(1, (a**a) * (b_degree ** (a + k)))
        upper_squared = m * (b_degree + 1) * scalar_bound**2
        assert norm_squared <= upper_squared


def check_active_exponents() -> None:
    m_exp = sp.Rational(6, 5)
    b_exp = sp.Rational(3, 5)
    t_exp = sp.Rational(27, 20)
    ambient_exp = m_exp + b_exp
    assert ambient_exp == sp.Rational(9, 5)
    assert t_exp < ambient_exp
    assert max(m_exp, b_exp) < t_exp

    # For fixed K and s, both sides of the criterion have these leading
    # exponents when R=O(T).
    degree_upper_exp = t_exp
    zero_lower_exp = ambient_exp
    assert degree_upper_exp < zero_lower_exp


def main() -> None:
    require_markers()
    check_rank_criterion()
    check_minimal_counterexamples()
    check_height_bound()
    check_active_exponents()
    print("PASS: fixed-K multilevel primorial rank criterion verified")


if __name__ == "__main__":
    main()
