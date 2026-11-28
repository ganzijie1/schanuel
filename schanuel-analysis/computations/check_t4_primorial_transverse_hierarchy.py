"""Checks the primorial transverse hierarchy and its proved rank scope."""

from __future__ import annotations

from math import comb, prod
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-PRIMORIAL-TRANSVERSE-HIERARCHY-AUDIT.md"


def falling(n: int, i: int) -> int:
    return prod(n - q for q in range(i))


def jet_row(m: int, b_degree: int, a: int, k: int = 0) -> list[int]:
    return [
        falling(a, i) * j ** (a - i + k) if i <= a else 0
        for j in range(b_degree + 1)
        for i in range(m)
    ]


def jet_matrix(m: int, b_degree: int, t: int) -> sp.Matrix:
    return sp.Matrix([jet_row(m, b_degree, h) for h in range(t)])


def determinantal_divisor(matrix: sp.Matrix) -> int:
    rank = matrix.rank()
    smith = smith_normal_form(matrix, domain=ZZ)
    return prod(abs(int(smith[i, i])) for i in range(rank))


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "PRIMORIAL_ROW_IDENTITY_KA:                         PROVED",
        "ONE_LEVEL_TRANSVERSE_RANK_CRITERION:               PROVED",
        "ONE_LEVEL_COMMON_KERNEL_RANK:                      EXACT_UNDER_CRITERION",
        "ONE_LEVEL_SHIFT_ACTION:                            LOWER_TRIANGULAR_PASCAL",
        "MULTILEVEL_SHIFT_ACTION:                           BIVARIATE_LOWER_TRIANGULAR",
        "SUCCESSIVE_IMAGE_GCD_FORMULA:                      PROVED_BY_DETERMINANTAL_DIVISORS",
        "ACTIVE_PROVED_SHORT_DUAL_BATCH:                    R_EQUALS_o_T_OVER_LOG_T",
        "ACTIVE_BULK_SHORT_BASIS:                           NOT_PROVED",
        "MULTILEVEL_UNIFORM_KR_INDEPENDENCE:                NOT_PROVED",
        "SCHANUEL_PROVED:                                   FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def check_prime_row_identity() -> None:
    # The a=6 example deliberately has a>p, which is allowed.
    for m, b_degree, prime, k, a in (
        (3, 4, 5, 1, 0),
        (3, 4, 5, 2, 6),
        (4, 6, 7, 3, 8),
    ):
        raw = jet_row(m, b_degree, k * prime + a)
        transverse = jet_row(m, b_degree, a, k)
        assert all((u - v) % prime == 0 for u, v in zip(raw, transverse))


def check_one_level_rank() -> None:
    cases = (
        (2, 3, 4, 2),
        (3, 4, 7, 4),
        (4, 5, 9, 5),
    )
    for m, b_degree, t, r in cases:
        assert t + r - 3 < (m - 1) * (b_degree + 1)
        assert r <= m * b_degree
        base = jet_matrix(m, b_degree, t)
        extra = sp.Matrix([jet_row(m, b_degree, a, 1) for a in range(r)])
        assert base.rank() == t
        assert base.col_join(extra).rank() == t + r
        assert m * (b_degree + 1) - (t + r) >= 0

    # Beyond the criterion, mere row counting does not force independence.
    m, b_degree, t, r = 3, 2, 6, 3
    augmented = jet_matrix(m, b_degree, t).col_join(
        sp.Matrix([jet_row(m, b_degree, a, 1) for a in range(r)])
    )
    assert augmented.rows == augmented.cols == 9
    assert augmented.rank() == 8


def image_gcds(m: int, b_degree: int, t: int, r: int) -> tuple[list[int], list[int]]:
    base = jet_matrix(m, b_degree, t)
    base_divisor = determinantal_divisor(base)
    individual: list[int] = []
    successive: list[int] = []
    current = base
    current_divisor = base_divisor
    for a in range(r):
        row = sp.Matrix([jet_row(m, b_degree, a, 1)])
        one = base.col_join(row)
        assert one.rank() == t + 1
        individual.append(determinantal_divisor(one) // base_divisor)

        extended = current.col_join(row)
        assert extended.rank() == current.rank() + 1
        extended_divisor = determinantal_divisor(extended)
        successive.append(extended_divisor // current_divisor)
        current = extended
        current_divisor = extended_divisor
    return individual, successive


def check_image_gcds() -> None:
    assert image_gcds(2, 3, 4, 4) == ([6, 2, 2, 2], [6, 2, 2, 18])
    assert image_gcds(3, 4, 7, 4) == ([30, 30, 6, 6], [30, 30, 6, 6])

    # In the second example, p=5 is in the predicted primorial for a=0,1.
    individual, successive = image_gcds(3, 4, 7, 4)
    for a in (0, 1):
        assert individual[a] % 5 == 0
        assert successive[a] % individual[a] == 0


def check_shift_covariance() -> None:
    m, b_degree, shift = 4, 5, 3
    for k in range(1, 4):
        for a in range(4):
            shifted = [
                falling(a, i) * (j + shift) ** (a - i + k) if i <= a else 0
                for j in range(b_degree + 1)
                for i in range(m)
            ]
            expanded = [0] * len(shifted)
            for b in range(a + 1):
                for c in range(k + 1):
                    scalar = comb(a, b) * comb(k, c) * shift ** (a - b + k - c)
                    row = jet_row(m, b_degree, b, c)
                    expanded = [u + scalar * v for u, v in zip(expanded, row)]
            assert shifted == expanded


def multilevel_increment(m: int, b_degree: int, t: int, k_max: int, r: int) -> int:
    base = jet_matrix(m, b_degree, t)
    extra = sp.Matrix(
        [
            jet_row(m, b_degree, a, k)
            for k in range(1, k_max + 1)
            for a in range(r)
        ]
    )
    return base.col_join(extra).rank() - base.rank()


def check_multilevel_ranks() -> None:
    assert multilevel_increment(3, 3, 6, 2, 3) == 6
    assert multilevel_increment(4, 4, 10, 3, 3) == 9
    # Saturation at the kernel dimension is also visible exactly.
    assert multilevel_increment(3, 3, 6, 3, 3) == 6


def check_active_exponents() -> None:
    m_exp = sp.Rational(6, 5)
    b_exp = sp.Rational(3, 5)
    t_exp = sp.Rational(27, 20)
    dimension_exp = m_exp + b_exp
    assert dimension_exp == sp.Rational(9, 5)
    assert t_exp < dimension_exp
    assert t_exp < m_exp + b_exp
    assert t_exp > max(m_exp, b_exp)


def main() -> None:
    require_markers()
    check_prime_row_identity()
    check_one_level_rank()
    check_image_gcds()
    check_shift_covariance()
    check_multilevel_ranks()
    check_active_exponents()
    print("PASS: primorial transverse hierarchy verified in the proved scope")


if __name__ == "__main__":
    main()
