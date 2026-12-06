#!/usr/bin/env python3
"""Exact checks for Note 1949's fourth target layer."""

from math import factorial

import sympy as sp


def endpoint_moments(scale, max_degree):
    length = 59 * scale
    endpoint = length - 1
    shift = 7 * scale
    a_parameter = length + shift + 1
    endpoint_weight = sp.Rational(
        factorial(a_parameter - 1), 2 * length
    )
    rho = [
        sp.Rational(
            factorial(a_parameter - k - 1),
            factorial(a_parameter - 1),
        )
        * sp.Rational(2 * length, 2 * length - k)
        for k in range(endpoint + 1)
    ]
    moments = [
        endpoint_weight
        * sum(
            (-1) ** k * rho[k] * (endpoint - k) ** degree
            for k in range(endpoint + 1)
        )
        for degree in range(max_degree + 1)
    ]
    return moments


def exceptional_scales():
    for scale in (1, 2):
        max_shift = 10 * scale - 8
        moments = endpoint_moments(scale, max_shift + 6)
        for shift in range(max_shift + 1):
            determinant = sp.Matrix(
                4, 4, lambda i, j: moments[shift + i + j]
            ).det(method="domain-ge")
            # binom(4, 2) is even, so E_4=D_4.
            assert determinant > 0


def uniform_constants():
    for scale in range(3, 100):
        length = 59 * scale
        shift = 7 * scale
        q_bound = sp.Rational(
            length + 2, (shift + 2) * (length + 1)
        )
        assert q_bound < sp.Rational(1, 22)
        assert 16 * q_bound < 1
        assert 16 * q_bound**3 / (1 - 16 * q_bound) < 1


def main():
    uniform_constants()
    exceptional_scales()
    print("Note 1949 fourth-target-layer checks: PASS")


if __name__ == "__main__":
    main()
