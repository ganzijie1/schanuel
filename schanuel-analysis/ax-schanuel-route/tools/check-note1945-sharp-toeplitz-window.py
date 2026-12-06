#!/usr/bin/env python3
"""Exact checks for Note 1945's sharp finite Toeplitz window."""

import argparse
from math import factorial

import sympy as sp


def moments(scale):
    length = 59 * scale
    shift = 7 * scale
    return [
        sum(
            sp.Rational(
                (-1) ** (length - 1 - n) * factorial(n + shift + 1),
                n + length + 1,
            )
            * n**degree
            for n in range(length)
        )
        for degree in range(10 * scale - 1)
    ]


def e_minor(mu, order, shift):
    matrix = sp.Matrix(
        order, order, lambda i, j: mu[shift + i + j]
    )
    return (-1) ** (order * (order - 1) // 2) * matrix.det(
        method="domain-ge"
    )


def sharp_triangle(scale, mu):
    count = 0
    values = {(0, t): sp.Integer(1) for t in range(10 * scale + 1)}
    for order in range(1, 4 * scale + 1):
        for shift in range(10 * scale - 2 * order + 1):
            value = e_minor(mu, order, shift)
            assert value > 0
            values[order, shift] = value
            count += 1
    assert count == 24 * scale * scale

    # Desnanot--Jacobi on every cell for which all four terms were stored.
    for order in range(1, 4 * scale):
        for shift in range(10 * scale - 2 * (order + 1) + 1):
            assert (
                values[order + 1, shift]
                * values[order - 1, shift + 2]
                == values[order, shift + 1] ** 2
                - values[order, shift] * values[order, shift + 2]
            )


def global_pf3_counterexample(scale, mu):
    matrix = sp.Matrix(
        [
            [mu[5], mu[4], 0],
            [mu[6], mu[5], mu[0]],
            [mu[8], mu[7], mu[2]],
        ]
    )
    assert matrix.det(method="domain-ge") < 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--max-scale",
        type=int,
        default=4,
        help="full exact triangle; scales 5 and 6 are substantially slower",
    )
    args = parser.parse_args()
    assert 1 <= args.max_scale <= 6

    for scale in range(1, max(args.max_scale, 5) + 1):
        mu = moments(scale)
        global_pf3_counterexample(scale, mu)
        if scale <= args.max_scale:
            sharp_triangle(scale, mu)
        print({"scale": scale, "triangle": scale <= args.max_scale})
    print("Note 1945 sharp Toeplitz-window checks: PASS")


if __name__ == "__main__":
    main()
