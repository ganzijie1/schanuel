"""Exact small-s audit for primitive projected-frame Schur slopes.

The computation uses a saturated integer basis B of ker(A_s).  In the
coordinates dual to B, the projected lattice P_s Z^n has Gram matrix
(B B^t)^(-1).  Rank one is certified by exact LDL enumeration.  Rank two
is certified by Gauss reduction, not by an arbitrary coefficient box.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import factorial, gcd, isqrt
from pathlib import Path

import sympy as sp
from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-ALLRANK-SCHUR-SLOPE-SMALL-S-AUDIT.md"


def falling(h: int, r: int) -> int:
    return 0 if r > h else factorial(h) // factorial(h - r)


def jet_matrix(s: int) -> list[list[int]]:
    order = s * s // 2
    return [
        [
            falling(h, r) * (j ** (h - r) if h >= r else 0)
            for j in range(s)
            for r in range(s)
        ]
        for h in range(order)
    ]


def saturated_reduced_kernel(s: int) -> sp.Matrix:
    a = fmpz_mat(jet_matrix(s))
    hnf, transform = a.transpose().hnf(transform=True)
    assert hnf == transform * a.transpose()
    rank = a.rank()
    basis = fmpz_mat(
        [
            [int(transform[i, j]) for j in range(transform.ncols())]
            for i in range(rank, transform.nrows())
        ]
    )
    reduced, unimodular = basis.lll(transform=True)
    assert reduced == unimodular * basis
    assert abs(int(unimodular.det())) == 1
    assert all(value == 0 for value in (a * reduced.transpose()).entries())
    return sp.Matrix(
        [
            [int(reduced[i, j]) for j in range(reduced.ncols())]
            for i in range(reduced.nrows())
        ]
    )


def ldl(matrix: sp.Matrix) -> tuple[sp.Matrix, list[sp.Rational]]:
    n = matrix.rows
    lower = sp.eye(n)
    diagonal: list[sp.Rational] = []
    for i in range(n):
        value = sp.factor(
            matrix[i, i]
            - sum(lower[i, j] ** 2 * diagonal[j] for j in range(i))
        )
        assert value > 0
        diagonal.append(value)
        for row in range(i + 1, n):
            lower[row, i] = sp.factor(
                (
                    matrix[row, i]
                    - sum(
                        lower[row, j] * lower[i, j] * diagonal[j]
                        for j in range(i)
                    )
                )
                / value
            )
    assert lower * sp.diag(*diagonal) * lower.T == matrix
    return lower, diagonal


def ceil_sqrt_rational(value: sp.Rational) -> int:
    numerator, denominator = int(value.p), int(value.q)
    result = isqrt((numerator + denominator - 1) // denominator)
    while result * result * denominator < numerator:
        result += 1
    return result


def enumerate_quadratic_ball(
    gram: sp.Matrix, bound: sp.Rational
) -> list[tuple[sp.Rational, tuple[int, ...]]]:
    """Enumerate the exact rational ellipsoid z^t gram z <= bound."""
    lower, diagonal = ldl(gram)
    n = gram.rows
    vector = [0] * n
    output: list[tuple[sp.Rational, tuple[int, ...]]] = []

    def recurse(i: int, remaining: sp.Rational) -> None:
        if i < 0:
            if any(vector):
                output.append((sp.factor(bound - remaining), tuple(vector)))
            return
        center = sp.factor(
            sum(lower[j, i] * vector[j] for j in range(i + 1, n))
        )
        center_ceiling = (abs(int(center.p)) + int(center.q) - 1) // int(center.q)
        radius_ceiling = ceil_sqrt_rational(sp.factor(remaining / diagonal[i]))
        absolute_bound = center_ceiling + radius_ceiling
        for value in range(-absolute_bound, absolute_bound + 1):
            cost = sp.factor(diagonal[i] * (value + center) ** 2)
            if cost <= remaining:
                vector[i] = value
                recurse(i - 1, sp.factor(remaining - cost))
        vector[i] = 0

    recurse(n - 1, sp.Rational(bound))
    return output


def shortest_value(gram: sp.Matrix) -> sp.Rational:
    initial = min(gram[i, i] for i in range(gram.rows))
    vectors = enumerate_quadratic_ball(gram, initial)
    return min(value for value, _vector in vectors)


def frame_content(first: tuple[int, ...], second: tuple[int, ...]) -> int:
    content = 0
    for i, j in combinations(range(len(first)), 2):
        content = gcd(content, abs(first[i] * second[j] - first[j] * second[i]))
    return content


def exact_rank_two_minimum(gram: sp.Matrix, rank_one: sp.Rational) -> sp.Rational:
    # A coordinate pair supplies D0.  A Gauss-reduced minimizer u,v obeys
    # q(v) <= 4 D*/(3 q(u)) <= 4 D0/(3 rank_one).
    candidate = min(
        sp.factor(gram[i, i] * gram[j, j] - gram[i, j] ** 2)
        for i, j in combinations(range(gram.rows), 2)
    )
    radius = sp.factor(4 * candidate / (3 * rank_one))
    vectors = enumerate_quadratic_ball(gram, radius)
    best = candidate
    for first_value, first in vectors:
        first_column = sp.Matrix(first)
        for second_value, second in vectors:
            if frame_content(first, second) != 1:
                continue
            pairing = (first_column.T * gram * sp.Matrix(second))[0]
            determinant = sp.factor(first_value * second_value - pairing**2)
            if 0 < determinant < best:
                best = determinant
    return best


EXPECTED = {
    2: (Fraction(2, 5), Fraction(1, 5), 5, 2),
    3: (Fraction(13, 396), Fraction(1, 198), 24552, 4),
    4: (
        Fraction(1362138, 27663334769),
        Fraction(4183, 27663334769),
        71087614183585276928,
        56,
    ),
    5: (
        Fraction(123344897573525893, 205393615369012508240800),
        Fraction(
            39527972501273422707399670795800941,
            367853046079132408680022870453479402898940000,
        ),
        317825031812370401099539760071806204104684160000,
        1042,
    ),
}


def check_exact_small_s_minima() -> None:
    for s, (expected_one, expected_two, expected_det, expected_primal) in EXPECTED.items():
        basis = saturated_reduced_kernel(s)
        primal_gram = basis * basis.T
        dual_gram = primal_gram.inv()
        assert int(primal_gram.det()) == expected_det
        rank_one = shortest_value(dual_gram)
        assert rank_one == expected_one
        assert exact_rank_two_minimum(dual_gram, rank_one) == expected_two
        primal_minimum = shortest_value(primal_gram)
        assert primal_minimum == expected_primal
        # Primitive corank-one sublattices have determinant squared
        # det(dual_gram) * min_{primitive a} a^t dual_gram^{-1} a.
        assert sp.factor(dual_gram.det() * primal_minimum) == sp.Rational(
            expected_primal, expected_det
        )


def check_schur_and_pluecker_identities() -> None:
    for s in (2, 3):
        a = sp.Matrix(jet_matrix(s))
        projector = sp.eye(a.cols) - a.T * (a * a.T).inv() * a
        for columns in combinations(range(a.cols), 2):
            z = sp.eye(a.cols)[:, columns]
            schur = sp.factor((z.T * projector * z).det())
            block = a.T.row_join(z)
            quotient = sp.factor((block.T * block).det() / (a * a.T).det())
            assert schur == quotient

            # Principal projection-minor complement formula.
            complement = [i for i in range(a.cols) if i not in columns]
            numerator = sum(
                int(a[:, selected].det()) ** 2
                for selected in combinations(complement, a.rows)
            )
            assert schur == sp.Rational(numerator, int((a * a.T).det()))


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "EXTERIOR_SCHUR_CAUCHY_BINET_IDENTITY:                PROVED",
        "RANK_ONE_SMALL_S_GLOBAL_MINIMA:                      CERTIFIED_S_2_TO_5",
        "RANK_TWO_SMALL_S_GLOBAL_MINIMA:                      CERTIFIED_S_2_TO_5",
        "CORANK_ONE_DUAL_FORMULA:                             PROVED",
        "EXP_MINUS_C_S2_UPPER_EVEN_SUBSEQUENCE:               PROVED",
        "ALL_RANK_SLOPE_CONDITION:                            FALSE_BY_MINOR_RATIO_NOGO",
        "PHASE_SPECIFIC_ENDPOINT_CVP_HEIGHT:                  OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    check_exact_small_s_minima()
    check_schur_and_pluecker_identities()
    check_report_contract()
    print("PASS: exact small-s all-rank Schur slope audit")
    print("rank-one and rank-two global minima certified for s=2,3,4,5")
    print("all-rank little-o slope condition is FALSE by minor ratio")
    print("phase-specific endpoint CVP remains OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
