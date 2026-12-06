#!/usr/bin/env python3
"""Exact checks for Note 1924's multiple-orthogonality audit."""

from __future__ import annotations

import math
from fractions import Fraction

import sympy as sp


def moment_interval(power: int, left: int, right: int) -> Fraction:
    return Fraction(right ** (power + 1) - left ** (power + 1), power + 1)


def check_at_failure() -> None:
    t = sp.symbols("t", real=True)
    n = 3
    w_a = sp.exp(t - 1) * (1 - t) ** (2 * n)
    w_b_negative = sp.exp(t) * (1 - t) ** (2 * n)
    assert sp.simplify(w_b_negative - sp.E * w_a) == 0
    # On (0,1), the extension of w_B is zero and the same form is nonzero.
    assert sp.simplify(-sp.E * w_a.subs(t, sp.Rational(1, 2))) != 0


def check_boundary_moment_formula() -> None:
    # Integral_{-infinity}^0 t^a e^t(1-t)^h dt
    # =(-1)^a sum_j binom(h,j)(a+j)!.
    for h in [0, 2, 4, 6]:
        for a in range(8):
            closed = (-1) ** a * sum(
                math.comb(h, j) * math.factorial(a + j) for j in range(h + 1)
            )
            t = sp.symbols("t", real=True)
            integral = sp.integrate(t**a * sp.exp(t) * (1 - t) ** h, (t, -sp.oo, 0))
            assert integral == closed
            assert (closed > 0) == (a % 2 == 0)


def check_shifted_angelesco_surrogate() -> None:
    # Exact moment matrices for uniform measures on [-1,0] and [0,1].
    # Columns are coefficients of Q of degree < r+s.
    for r, s, alpha, beta in [(2, 3, 1, 2), (3, 2, 4, 1), (4, 4, 3, 5)]:
        size = r + s
        rows: list[list[sp.Rational]] = []
        for k in range(r):
            rows.append(
                [
                    sp.Rational(moment_interval(alpha + k + j, -1, 0).numerator,
                                moment_interval(alpha + k + j, -1, 0).denominator)
                    for j in range(size)
                ]
            )
        for k in range(s):
            rows.append(
                [
                    sp.Rational(moment_interval(beta + k + j, 0, 1).numerator,
                                moment_interval(beta + k + j, 0, 1).denominator)
                    for j in range(size)
                ]
            )
        assert sp.Matrix(rows).det() != 0


def check_rank_one_can_cancel_positive_core() -> None:
    # Surrogate a=1 boundary row on Q=1:
    # int_0^1 t dt + e^-1 * (e/2) int_-inf^0 t e^t dt = 1/2-1/2=0.
    compact = sp.Rational(1, 2)
    negative_moment = -sp.E / 2
    assert sp.simplify(compact + sp.exp(-1) * negative_moment) == 0


def check_coefficient_pairing_is_constant_term() -> None:
    z = sp.symbols("z")
    q = [2, -3, 5, 7]
    lam = [11, 13, -17, 19]
    q_poly = sum(q[i] * z**i for i in range(len(q)))
    l_reversed = sum(lam[i] * z ** (-i) for i in range(len(lam)))
    constant_term = sp.expand(q_poly * l_reversed).coeff(z, 0)
    assert constant_term == sum(a * b for a, b in zip(q, lam))


def main() -> None:
    check_at_failure()
    check_boundary_moment_formula()
    check_shifted_angelesco_surrogate()
    check_rank_one_can_cancel_positive_core()
    check_coefficient_pairing_is_constant_term()
    print("Note 1924 multiple-orthogonality audit checks: PASS")


if __name__ == "__main__":
    main()
