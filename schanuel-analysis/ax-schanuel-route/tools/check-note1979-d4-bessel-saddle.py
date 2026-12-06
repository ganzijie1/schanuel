#!/usr/bin/env python3
"""Exact and numerical audits for Note 1979."""

from fractions import Fraction
from math import comb, exp, pi, prod

import sympy as sp


def check_exact_ratio_and_bessel_identity():
    N, r = sp.symbols("N r", integer=True, positive=True)
    ratio = ((4 * N - r) ** 2
             / ((r + 1) ** 2 * (62 * N + r + 1))
             * (114 * N + r + 1) / (114 * N + r))
    assert sp.limit(ratio * (r + 1) ** 2 / N, N, sp.oo) == sp.Rational(8, 31)

    x, A, D = sp.symbols("x A D", real=True, nonzero=True)
    bessel = {
        0: A,
        1: D,
        -1: -D,
        2: 2 * D / x - A,
        -2: 2 * D / x - A,
    }
    bessel[3] = 4 * bessel[2] / x - D
    bessel[-3] = -bessel[3]
    matrix = sp.Matrix(4, 4, lambda i, j: bessel[i - j])
    determinant = sp.factor(matrix.det())
    positive_form = sp.factor(
        16 / x**4 * ((x * (A**2 + D**2) - 2 * A * D) ** 2 + D**4))
    assert sp.factor(determinant - positive_form) == 0


def normalized_exact_sum(N):
    n, K, B = 4 * N, 66 * N, 118 * N
    falling = 1
    moments = [0] * 7
    for k in range(n + 1):
        if k:
            falling *= K - k + 1
        coefficient = ((-1) ** k * comb(n, k) ** 2
                       * falling * (B - k))
        power = 1
        for j in range(7):
            moments[j] += coefficient * power
            power *= k
    hankel = sp.det(sp.Matrix(4, 4, lambda i, j: moments[i + j]))

    top = range(n - 3, n + 1)
    endpoint = (-1) ** sum(top) * 12**2
    for k in top:
        endpoint *= (comb(n, k) ** 2
                     * prod(range(K - k + 1, K + 1)) * (B - k))
    return Fraction(int(hankel), endpoint)


def check_exact_finite_values_and_formal_constant():
    expected = {
        5: 9.961328158959326,
        10: 11.280290495250807,
        20: 6.366740225595797,
        50: 7.683806916645833,
        100: 8.021720317312942,
        200: 7.483234826173401,
        500: 7.983603518555824,
    }
    for N, scaled_expected in expected.items():
        value = normalized_exact_sum(N)
        assert value > 0
        scaled = float(value) * N**2
        assert abs(scaled - scaled_expected) < 1e-11

    a = 8 / 31
    formal_constant = 4 * exp(4 * a * a) / (pi * pi * a * a)
    assert abs(formal_constant - 7.943191073707795) < 1e-13


if __name__ == "__main__":
    check_exact_ratio_and_bessel_identity()
    check_exact_finite_values_and_formal_constant()
    print("Note 1979 d=4 Bessel-saddle audit: PASS")
