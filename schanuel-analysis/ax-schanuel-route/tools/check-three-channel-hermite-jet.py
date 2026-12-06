#!/usr/bin/env python3
"""Audit the corrected three-channel Hermite jet of Note 1114."""

from __future__ import annotations

import argparse
from math import factorial

import sympy as sp


x, y = sp.symbols("x y")


def p(threshold: int, t: int, v: int):
    return sp.expand(x ** (t + v) * (1 + x) ** (threshold - t + v))


def hermite_coefficient(v: int, depth: int):
    if v == 0:
        return sp.Integer(int(depth == 0))
    return sp.Rational(
        factorial(v) * int(sp.functions.combinatorial.numbers.stirling(v + depth, v)),
        factorial(v + depth),
    )


def quotient_coordinates(threshold: int, polynomial):
    """Canonical (A,B,C) coordinates modulo (1+x)H_(threshold-1)."""
    polynomial = sp.expand(polynomial)
    q0 = p(threshold, threshold, 0)
    q_nm1 = p(threshold, threshold, threshold - 1)
    q_n = p(threshold, threshold, threshold)
    A = sp.expand((-1) ** threshold * polynomial.subs(x, -1))
    Q = sp.cancel((polynomial - A * q0) / (1 + x))
    h1 = sp.cancel(q_nm1 / (1 + x))
    h2 = sp.cancel(q_n / (1 + x))
    C = sp.expand(Q).coeff(x, 3 * threshold - 1)
    Q1 = sp.expand(Q - C * h2)
    delta = Q1.coeff(x, 3 * threshold - 4)
    delta -= (threshold - 1) * Q1.coeff(x, 3 * threshold - 3)
    B = -delta
    return sp.simplify(A), sp.simplify(B), sp.simplify(C)


def series_power_coefficients(power: int, max_depth: int):
    return [hermite_coefficient(power, h) for h in range(max_depth + 1)]


def toeplitz(coefficients, size: int):
    return sp.Matrix(
        size,
        size,
        lambda i, j: coefficients[j - i] if j >= i else 0,
    )


def audit_b(b: int, max_depth: int):
    N = 2 * b
    projected = []
    for depth in range(max_depth + 1):
        M = N + depth
        depth_columns = []
        for v in range(N + 1):
            coefficient = hermite_coefficient(v, depth)
            lifted = sp.expand(
                coefficient * x ** (2 * depth) * (1 + x) ** depth
                * p(N, N, v)
            )
            expected_polynomial = sp.expand(coefficient * p(M, M, v + depth))
            assert lifted == expected_polynomial
            actual = quotient_coordinates(M, lifted)
            expected = (
                coefficient if depth == 0 and v == 0 else 0,
                coefficient if v == N - 1 else 0,
                coefficient if v == N else 0,
            )
            assert actual == expected
            depth_columns.append(actual)
        block = sp.Matrix(3, N + 1, lambda i, j: depth_columns[j][i])
        expected_rank = 3 if depth == 0 else 2
        assert block.rank() == expected_rank
        projected.append(block)

    jet = sp.Matrix(
        [
            [hermite_coefficient(0, h) for h in range(3)],
            [hermite_coefficient(N - 1, h) for h in range(3)],
            [hermite_coefficient(N, h) for h in range(3)],
        ]
    )
    assert jet.det() == sp.Rational(N * (N - 1), 16)

    size = max_depth + 1
    A = series_power_coefficients(1, max_depth)
    common = series_power_coefficients(N - 1, max_depth)
    high = series_power_coefficients(N, max_depth)
    assert toeplitz(common, size) * toeplitz(A, size) == toeplitz(high, size)
    assert toeplitz(common, size).det() == 1

    return {
        "b": b,
        "N": N,
        "positive_depth_rank": projected[1].rank(),
        "first_three_depths_determinant": jet.det(),
        "B_first_lift": hermite_coefficient(N - 1, 1),
        "C_first_lift": hermite_coefficient(N, 1),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-b", type=int, default=8)
    parser.add_argument("--max-depth", type=int, default=10)
    args = parser.parse_args()
    assert args.max_b >= 1 and args.max_depth >= 2
    reports = [audit_b(b, args.max_depth) for b in range(1, args.max_b + 1)]
    print("PASS: the Hermite jet is one anchor plus a rank-two factorial tail")
    print(reports)


if __name__ == "__main__":
    main()
