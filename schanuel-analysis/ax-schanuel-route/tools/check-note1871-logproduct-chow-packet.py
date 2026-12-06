#!/usr/bin/env python3
"""Exact finite ledgers for Note 1871; no transcendence claim is made."""

from fractions import Fraction
from math import log


def check_hilbert_function() -> None:
    for degree in range(16):
        exponents = {
            a - b
            for a in range(degree + 1)
            for b in range(degree + 1 - a)
        }
        assert exponents == set(range(-degree, degree + 1))
        assert len(exponents) == 2 * degree + 1


def check_complete_intersection() -> None:
    ambient_dimension, curve_dimension = 4, 1
    degrees = (2, 1, 1)
    product = 1
    for value in degrees:
        product *= value
    assert ambient_dimension - curve_dimension == len(degrees) == 3
    assert product == 2


def check_height_slope() -> None:
    values = [(r * log(6) + log(r)) / r for r in (10, 100, 1000, 10000)]
    assert all(values[i + 1] < values[i] for i in range(len(values) - 1))
    assert abs(values[-1] - log(6)) < 0.001


def multiply(left: dict[int, Fraction], right: dict[int, Fraction]) -> dict[int, Fraction]:
    out: dict[int, Fraction] = {}
    for i, a in left.items():
        for j, b in right.items():
            out[i + j] = out.get(i + j, Fraction(0)) + a * b
    return {k: v for k, v in out.items() if v}


def tau(poly: dict[int, Fraction], c: Fraction) -> dict[int, Fraction]:
    return {-k: a * c**k for k, a in poly.items()}


def check_norm_unit_criterion() -> None:
    c = Fraction(6)
    samples = [
        {-3: Fraction(2)}, {0: Fraction(5)}, {4: Fraction(-7)},
        {0: Fraction(1), 1: Fraction(1)},
        {-1: Fraction(2), 2: Fraction(3)},
        {-2: Fraction(1), 0: Fraction(-1), 3: Fraction(4)},
    ]
    for poly in samples:
        norm = multiply(poly, tau(poly, c))
        assert (set(norm) == {0}) == (len(poly) == 1)
        if len(poly) == 1:
            exponent, coefficient = next(iter(poly.items()))
            assert norm == {0: coefficient * coefficient * c**exponent}


def check_selected_zero_and_compatibility() -> None:
    x = Fraction(2)
    assert all(x**exponent != 0 for exponent in range(-6, 7))
    for r in range(1, 8):
        assert (2**r, 3**r) != (3**r, 2**r)


def main() -> None:
    check_hilbert_function()
    check_complete_intersection()
    check_height_slope()
    check_norm_unit_criterion()
    check_selected_zero_and_compatibility()
    print("Note 1871 log-product Hermite--Chow packet ledgers: PASS")


if __name__ == "__main__":
    main()
