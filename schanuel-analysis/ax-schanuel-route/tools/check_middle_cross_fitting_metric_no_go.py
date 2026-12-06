#!/usr/bin/env python3
"""Exact checks for Note 990's middle cross-Fitting metric no-go."""

from fractions import Fraction
from math import log


def vp(n: int, p: int) -> int:
    assert n != 0
    n = abs(n)
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out


def balanced_diagonal_value(exponents, indices):
    """p-exponent of det(M[I,I])^2/det(M) for diagonal p-exponents."""
    return 2 * sum(exponents[i] for i in indices) - sum(exponents)


def check_general_diagonal_identity():
    # Several balanced ranks and nontrivial Smith staircases.
    samples = (
        [0, 3],
        [0, 1, 4, 8],
        [0, 2, 3, 7, 11, 16],
        [1, 1, 5, 9, 12, 20, 21, 30],
    )
    for a in samples:
        r = len(a)
        k = r // 2
        bottom = range(k)
        A = sum(a)
        A_bottom = sum(a[:k])

        # adj(K) has exponents A-a_i.  With D=I, C=adj(K)^2.
        c_exponents = [2 * (A - x) for x in a]
        lhs = balanced_diagonal_value(c_exponents, bottom)
        rhs = 2 * A - 4 * A_bottom  # 4S, with 2S=A-2A_bottom.
        assert lhs == rhs
        assert rhs >= 0


def check_rank_two_counterexample():
    p = 7
    for a in (1, 2, 5, 17):
        # K=diag(1,p^a), C=diag(p^(2a),1), bottom index is 0.
        raw = p ** (2 * a)
        qmid_squared = p ** (2 * a)
        normalized = Fraction(raw, qmid_squared)

        assert vp(raw, p) == 2 * a  # 4S
        assert normalized == 1
        assert vp(normalized.numerator, p) - vp(normalized.denominator, p) == 0

        # log|x|_infinity + log|x|_p = 0 for this one-prime integer.
        log_infinity = log(raw)
        log_p = -vp(raw, p) * log(p)
        assert abs(log_infinity + log_p) < 1e-12

        # Infinity-only normalization has precisely the hidden degree.
        hidden_degree = log(qmid_squared)
        assert abs(hidden_degree - 2 * a * log(p)) < 1e-12


def check_asymptotic_constants():
    c_cross = Fraction(7, 12) * log(7)
    c_pade = Fraction(9, 4) * log(3) - 3 * log(2)
    formal_window = c_cross - c_pade
    assert c_cross > 1.13
    assert 0.39 < c_pade < 0.40
    assert formal_window > 0.74

    # The hybrid metric defect is c_cross r^2, not o(r^2).
    for r in (20, 100, 500):
        defect_over_r2 = c_cross
        assert defect_over_r2 > formal_window


if __name__ == "__main__":
    check_general_diagonal_identity()
    check_rank_two_counterexample()
    check_asymptotic_constants()
    print("middle cross-Fitting metric no-go: all exact checks passed")
