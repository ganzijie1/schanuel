#!/usr/bin/env python3
"""Exact checks for Note 1948's double-gap pairing."""

from itertools import combinations
from math import factorial

import sympy as sp


def endpoint_data(scale):
    length = 59 * scale
    endpoint = length - 1
    shift = 7 * scale
    a_parameter = length + shift + 1
    rho = [
        sp.Rational(
            factorial(a_parameter - k - 1),
            factorial(a_parameter - 1),
        )
        * sp.Rational(2 * length, 2 * length - k)
        for k in range(endpoint + 1)
    ]
    return length, endpoint, shift, rho


def third_gap_expansion(scale, power):
    length, endpoint, shift, rho = endpoint_data(scale)
    direct = sp.Integer(0)
    separated = sp.Integer(0)
    for k0, k1, k2 in combinations(range(endpoint + 1), 3):
        vandermonde_sq = (
            (k1 - k0) ** 2
            * (k2 - k1) ** 2
            * (k2 - k0) ** 2
        )
        positive = (
            rho[k0]
            * rho[k1]
            * rho[k2]
            * ((endpoint - k0) * (endpoint - k1) * (endpoint - k2)) ** power
            * vandermonde_sq
        )
        direct += (-1) ** (k0 + k1 + k2 + 3) * positive
        gap1 = k1 - k0
        gap2 = k2 - k1
        separated += (-1) ** (k0 + gap2 + 1) * positive
    assert direct == separated
    return direct


def uniform_constants(scale):
    length, endpoint, shift, rho = endpoint_data(scale)
    del endpoint, rho
    q_bound = sp.Rational(
        length + 2, (shift + 2) * (length + 1)
    )
    if scale >= 2:
        assert q_bound < sp.Rational(1, 15)
        assert q_bound**3 / (1 - 9 * q_bound) < sp.Rational(1, 1350)


def exceptional_scale():
    length, endpoint, shift, rho = endpoint_data(1)
    del length, shift
    endpoint_weight = sp.Rational(factorial(66), 118)
    moments = [
        endpoint_weight
        * sum(
            (-1) ** k * rho[k] * (endpoint - k) ** degree
            for k in range(endpoint + 1)
        )
        for degree in range(9)
    ]
    for power in range(5):
        determinant = sp.Matrix(
            3, 3, lambda i, j: moments[power + i + j]
        ).det(method="domain-ge")
        assert -determinant > 0
        assert -determinant == endpoint_weight**3 * third_gap_expansion(1, power)


def main():
    for scale in range(1, 10):
        uniform_constants(scale)
    exceptional_scale()
    print("Note 1948 third-target-layer checks: PASS")


if __name__ == "__main__":
    main()
