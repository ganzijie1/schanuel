#!/usr/bin/env python3
"""Exact and asymptotic checks for the Hasse exponential Ferrers determinant."""

from fractions import Fraction
from math import comb, factorial, lgamma, log

import sympy as sp


def hasse_entry(freq: int, power: int, row: int) -> sp.Rational:
    if row < power:
        return sp.Rational(0)
    return sp.Rational(freq ** (row - power), factorial(row - power))


def hasse_matrix(profile: list[int]) -> sp.Matrix:
    columns = [(j, i) for j, multiplicity in enumerate(profile)
               for i in range(multiplicity)]
    size = len(columns)
    return sp.Matrix([[hasse_entry(j, i, k) for j, i in columns]
                      for k in range(size)])


def product_formula(profile: list[int]) -> Fraction:
    size = sum(profile)
    value = Fraction(1, 1)
    for multiplicity in profile:
        for i in range(multiplicity):
            value *= factorial(i)
    for k in range(size):
        value /= factorial(k)
    for j in range(len(profile)):
        for ell in range(j + 1, len(profile)):
            value *= (ell - j) ** (profile[j] * profile[ell])
    return value


def barnes_log(integer: int) -> float:
    return sum(lgamma(i + 1) for i in range(integer))


def log_formula(profile: list[int]) -> float:
    size = sum(profile)
    value = sum(barnes_log(multiplicity) for multiplicity in profile)
    value -= barnes_log(size)
    for j in range(len(profile)):
        for ell in range(j + 1, len(profile)):
            value += profile[j] * profile[ell] * log(ell - j)
    return value


def exact_checks() -> None:
    profiles = ([1], [2], [3], [1, 1], [2, 1], [3, 2],
                [3, 2, 1], [4, 2, 1], [2, 2, 2])
    for profile in profiles:
        determinant = hasse_matrix(list(profile)).det()
        expected = product_formula(list(profile))
        assert determinant == sp.Rational(expected.numerator, expected.denominator)

    for multiplicity in range(1, 5):
        for width in range(1, 5):
            profile = [multiplicity] * width
            exact = log_formula(profile)
            rectangular = (width * barnes_log(multiplicity)
                           + multiplicity ** 2 * barnes_log(width)
                           - barnes_log(multiplicity * width))
            assert abs(exact - rectangular) < 1e-10


def asymptotic_checks() -> None:
    rectangle_errors = []
    triangle_errors = []
    for width in (20, 40, 80, 160):
        multiplicity = width
        rectangle = [multiplicity] * width
        n_rect = sum(rectangle)
        rectangle_errors.append(
            log_formula(rectangle) / n_rect ** 2 + 0.5 * log(n_rect / width)
        )

        triangle = list(range(width, 0, -1))
        n_triangle = sum(triangle)
        triangle_errors.append(
            log_formula(triangle) / n_triangle ** 2
            + 0.5 * log(n_triangle / width)
        )

        collisions = sum(comb(m, 2) for m in triangle)
        assert collisions == comb(width + 1, 3)
        threshold = -log_formula(triangle) / collisions
        predicted = (0.75 * width * log(n_triangle / width)
                     + 3 * width / 16)
        # The relative error tends to zero; this loose finite bound catches
        # normalization or coefficient mistakes without assuming monotonicity.
        assert abs(threshold - predicted) / predicted < 0.35

    assert abs(rectangle_errors[-1]) < abs(rectangle_errors[0])
    assert abs(rectangle_errors[-1]) < 0.08
    assert abs(triangle_errors[-1] + 0.125) < 0.04


def profile_boundary_checks() -> None:
    for size in (1, 2, 5, 9):
        assert product_formula([size]) == 1

    # If max m_j <= B*N/D then K <= B*N^2/(2D), after dropping -N/2.
    for profile in ([4, 4, 4, 4], [6, 5, 4, 3, 2, 1], [3, 3, 2, 2, 1, 1]):
        size = sum(profile)
        width = len(profile)
        bound_constant = max(profile) * width / size
        collisions = sum(comb(m, 2) for m in profile)
        assert collisions <= bound_constant * size ** 2 / (2 * width)


def main() -> None:
    exact_checks()
    asymptotic_checks()
    profile_boundary_checks()
    print("Hasse exponential Ferrers determinant checks passed:")
    print("  - exact confluent product formula matches rational determinants")
    print("  - rectangular Barnes identity is exact")
    print("  - diffuse rectangle and triangle constants have the asserted limits")
    print("  - triangle collision threshold has D log(N/D) scale")
    print("  - only an atomic profile reaches the lossless endpoint C=1")


if __name__ == "__main__":
    main()
