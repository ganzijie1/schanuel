"""Exact checks for the fraction-free primitive-exterior audit."""

from __future__ import annotations

from math import comb, factorial, gcd
from pathlib import Path

import sympy as sp

from check_t4_bost_hn_exterior_stepanov_semistability import (
    jet_matrix,
    saturated_integer_kernel,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-FRACTION-FREE-EXTERIOR-RECURRENCE-AUDIT.md"


def multiplication_matrix(poly: sp.Expr, t: sp.Symbol, m: int) -> sp.Matrix:
    expanded = sp.expand(poly)
    return sp.Matrix(
        m,
        m,
        lambda row, col: expanded.coeff(t, row - col) if row >= col else 0,
    )


def boundary_symbol(n: int, m: int, j: int, t: sp.Symbol) -> sp.Expr:
    value = sp.Integer(1)
    for a in range(1, j + 1):
        value *= (1 + t / sp.Integer(a)) ** (-m)
    for b in range(1, n - j + 1):
        value *= (1 - t / sp.Integer(b)) ** (-m)
    return sum(
        sp.diff(value, t, r).subs(t, 0) / factorial(r) * t**r
        for r in range(m)
    )


def residue_leading_factor(n: int, m: int, j: int) -> sp.Rational:
    return sp.Rational(
        (-1) ** (m * (n - j)),
        factorial(j) ** m * factorial(n - j) ** m,
    )


def check_normalized_adjacent_relation_and_index() -> None:
    t = sp.symbols("t")
    for n, m in ((2, 2), (3, 3), (5, 4)):
        for j in range(n):
            current = residue_leading_factor(n, m, j) * boundary_symbol(n, m, j, t)
            following = residue_leading_factor(n, m, j + 1) * boundary_symbol(
                n, m, j + 1, t
            )
            difference = sp.expand(
                (j + 1 + t) ** m * following
                - (-1) ** m * (n - j - t) ** m * current
            )
            assert all(difference.coeff(t, r) == 0 for r in range(m))

        for a in range(1, n + 1):
            operator = multiplication_matrix((a + t) ** m, t, m)
            assert operator.det() == a ** (m * m)

        first_left = multiplication_matrix((1 + t) ** m, t, m)
        first_right = multiplication_matrix((n - t) ** m, t, m)
        assert abs(first_left.det()) == 1
        assert abs(first_right.det()) == n ** (m * m) > 1


def local_jet_block(m: int, j: int, degree: int) -> sp.Matrix:
    return sp.Matrix(
        m,
        degree,
        lambda q, s: comb(s, q) * j ** (s - q) if q <= s else 0,
    )


def check_no_closed_local_block_recurrence() -> None:
    x = sp.symbols("x")
    for m, j, degree in ((2, 0, 5), (3, 1, 7), (4, 2, 9)):
        coefficients = sp.Matrix(
            [sp.expand((x - j) ** m).coeff(x, s) for s in range(degree)]
        )
        at_j = local_jet_block(m, j, degree) * coefficients
        at_next = local_jet_block(m, j + 1, degree) * coefficients
        assert at_j == sp.zeros(m, 1)
        assert at_next != sp.zeros(m, 1)


def check_schur_complement_exterior_identity() -> None:
    # S is primitive (a direct summand), while the chosen quotient classes
    # are primitive.  The identity is exact and the numerator Gram
    # determinant is an integer.
    r = sp.Matrix(
        [
            [1, 0],
            [1, 1],
            [0, 1],
            [0, 0],
            [0, 0],
        ]
    )
    y = sp.Matrix(
        [
            [2, 1],
            [-1, 0],
            [1, -1],
            [1, 0],
            [0, 1],
        ]
    )
    projector = sp.eye(r.rows) - r * (r.T * r).inv() * r.T
    lhs = sp.factor((y.T * projector * y).det())
    joined = sp.Matrix.hstack(r, y)
    rhs = sp.factor((joined.T * joined).det() / (r.T * r).det())
    assert lhs == rhs
    assert (joined.T * joined).det().is_Integer
    assert (joined.T * joined).det() >= 1
    assert lhs >= 1 / (r.T * r).det()


def check_rank_one_counterexample_certificate() -> None:
    jets = jet_matrix(1, 5, 4)
    kernel = saturated_integer_kernel(jets)
    gram = kernel.T * kernel
    representative = sp.Matrix(
        [44, -30, 20, -18, 7, -9, 1, -3, 0, 0, 0, 0]
    )
    abstract_class = kernel.T * representative
    assert gcd(*[abs(int(value)) for value in abstract_class]) == 1
    norm_squared = (abstract_class.T * gram.inv() * abstract_class)[0]
    kernel_gram_det = gram.det()
    kernel_rank = kernel.cols
    assert norm_squared == sp.Rational(416, 4825)
    assert kernel_gram_det == 6991425
    assert kernel_rank == 8
    assert norm_squared**kernel_rank * kernel_gram_det < 1


def check_exterior_rank_amplification() -> None:
    for dimension, rank, exterior_rank in ((8, 4, 2), (9, 4, 3), (10, 4, 5)):
        expected = comb(dimension, exterior_rank) - comb(
            dimension - rank, exterior_rank
        )
        counted = sum(
            1
            for subset in __import__("itertools").combinations(
                range(dimension), exterior_rank
            )
            if any(index < rank for index in subset)
        )
        assert counted == expected
        assert expected > rank


def check_active_exponents() -> None:
    # log covol has exponent 27/10.  Dividing by q=N^gamma gives o(N)
    # exactly when gamma>17/10.
    covol_exponent = sp.Rational(27, 10)
    threshold = covol_exponent - 1
    assert threshold == sp.Rational(17, 10)
    beta = sp.Rational(11, 20)
    kernel_rank_exponent = sp.Rational(6, 5) + beta
    assert kernel_rank_exponent == sp.Rational(7, 4) > threshold


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "ALL_RANK_SCHUR_COMPLEMENT_IDENTITY:                 PROVED",
        "UNIVERSAL_PRIMITIVE_EXTERIOR_BOUND:                 1/covol(L)",
        "HIGH_RANK_GAMMA_GREATER_THAN_17_OVER_10:            CLOSED",
        "ADJACENT_TRANSFER_PRESERVES_PRIMITIVITY:            FALSE",
        "CLOSED_LOCAL_BLOCK_RECURRENCE_FOR_M_j:              IMPOSSIBLE_FOR_d>m",
        "RANK_FOUR_SURVIVES_EXTERIOR_POWER_UNIFORMLY:         FALSE",
        "LOW_AND_MEDIUM_RANK_NEAR_SEMISTABILITY:              OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_normalized_adjacent_relation_and_index()
    check_no_closed_local_block_recurrence()
    check_schur_complement_exterior_identity()
    check_rank_one_counterexample_certificate()
    check_exterior_rank_amplification()
    check_active_exponents()
    check_report_contract()
    print("T4 fraction-free exterior recurrence audit: PASS")


if __name__ == "__main__":
    main()
