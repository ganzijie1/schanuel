#!/usr/bin/env python3
"""Exact checks for Note 1946's hypergeometric Euler-Wronskian form."""

from fractions import Fraction
from math import factorial

import sympy as sp


def endpoint_data(scale):
    length = 59 * scale
    endpoint = length - 1
    a_parameter = 66 * scale + 1
    rho = [
        sp.Rational(
            factorial(a_parameter - k - 1),
            factorial(a_parameter - 1),
        )
        * sp.Rational(2 * length, 2 * length - k)
        for k in range(endpoint + 1)
    ]
    return length, endpoint, a_parameter, rho


def check_scale(scale):
    length, endpoint, a_parameter, rho = endpoint_data(scale)

    for k in range(endpoint):
        assert rho[k + 1] / rho[k] == sp.Rational(
            2 * length - k,
            (a_parameter - k - 1) * (2 * length - k - 1),
        )
        assert rho[k + 1] < rho[k]

    # Compare the endpoint and original formulas, and verify the
    # Euler-Wronskian identity for several shifts and orders.
    max_degree = 8
    original = [
        sum(
            sp.Rational(
                (-1) ** (length - 1 - n)
                * factorial(n + 7 * scale + 1),
                n + length + 1,
            )
            * n**degree
            for n in range(length)
        )
        for degree in range(max_degree + 1)
    ]
    a_endpoint = sp.Rational(factorial(a_parameter - 1), 2 * length)
    reversed_moments = [
        a_endpoint
        * sum(
            (-1) ** k * rho[k] * (endpoint - k) ** degree
            for k in range(endpoint + 1)
        )
        for degree in range(max_degree + 1)
    ]
    assert original == reversed_moments
    assert all(value > 0 for value in original)

    for order in (1, 2, 3):
        for shift in range(3):
            direct = sp.Matrix(
                order,
                order,
                lambda i, j: original[shift + i + j],
            ).det(method="domain-ge")
            theta_gram = sp.Matrix(
                order,
                order,
                lambda i, j: a_endpoint
                * sum(
                    (-1) ** k
                    * rho[k]
                    * (endpoint - k) ** shift
                    * k ** (i + j)
                    for k in range(endpoint + 1)
                ),
            ).det(method="domain-ge")
            assert direct == theta_gram


def monotone_ratio_counterexample():
    weights = [Fraction(1), Fraction(1, 10), Fraction(1, 100), Fraction(1, 500)]
    ratios = [weights[k + 1] / weights[k] for k in range(3)]
    assert ratios == [Fraction(1, 10), Fraction(1, 10), Fraction(1, 5)]
    moments = [
        sum((-1) ** k * weights[k] * k**degree for k in range(4))
        for degree in range(5)
    ]
    determinant = sp.Matrix(
        3, 3, lambda i, j: sp.Rational(moments[i + j].numerator, moments[i + j].denominator)
    ).det(method="domain-ge")
    assert -determinant == sp.Rational(-311, 125000)


def main():
    for scale in (1, 2, 3, 4):
        check_scale(scale)
    monotone_ratio_counterexample()
    print("Note 1946 hypergeometric-Wronskian checks: PASS")


if __name__ == "__main__":
    main()
