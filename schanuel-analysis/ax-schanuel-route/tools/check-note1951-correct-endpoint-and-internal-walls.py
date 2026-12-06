#!/usr/bin/env python3
"""Exact checks for Note 1951's corrections."""

from math import comb, factorial

import sympy as sp


def endpoint_laws(scale):
    length = 59 * scale
    endpoint = length - 1
    shift = 7 * scale
    a = [
        sp.Rational(factorial(n + shift + 1), n + length + 1)
        for n in range(length)
    ]
    q = [a[n] / comb(endpoint, n) for n in range(length)]
    for k in range(endpoint + 1):
        rho = a[endpoint - k] / a[endpoint]
        beta_prime_moment = sp.Rational(1, comb(endpoint, k))
        assert q[endpoint - k] / q[endpoint] == rho * beta_prime_moment


def internal_wall():
    z = sp.symbols("z")
    M = sp.symbols("M", integer=True, positive=True)
    h = (z - 1) ** M
    theta_h = z * sp.diff(h, z)
    theta2_h = z * sp.diff(theta_h, z)
    target = M * z * (z - 1) ** (M - 2) * (M * z - 1)
    assert sp.simplify(theta2_h / target) == 1


def discrete_compound(scale, order, shift_power):
    length = 59 * scale
    endpoint = length - 1
    shift = 7 * scale
    weights = [
        sp.Rational(
            (-1) ** (endpoint - n) * factorial(n + shift + 1),
            n + length + 1,
        )
        for n in range(length)
    ]
    moments = [
        sum(weights[n] * n**degree for n in range(length))
        for degree in range(shift_power, shift_power + 2 * order - 1)
    ]
    determinant = sp.Matrix(
        order, order, lambda i, j: moments[i + j]
    ).det(method="domain-ge")

    # Cauchy--Binet is checked directly at modest order.
    if order == 2:
        ensemble = sum(
            weights[n0]
            * weights[n1]
            * (n0 * n1) ** shift_power
            * (n1 - n0) ** 2
            for n0 in range(length)
            for n1 in range(n0 + 1, length)
        )
        assert determinant == ensemble


def main():
    for scale in (1, 2, 3):
        endpoint_laws(scale)
    internal_wall()
    for shift_power in range(5):
        discrete_compound(1, 2, shift_power)
    print("Note 1951 corrected endpoint/Andreief checks: PASS")


if __name__ == "__main__":
    main()
