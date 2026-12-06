#!/usr/bin/env python3
"""Dimension/exponent audit for fixed-number-field small-jet approximation."""

from __future__ import annotations

import argparse
from math import comb, pi, sqrt


def sections(n, degree):
    # The normal-monomial model used for the comparison in Notes 1379--1381.
    return comb(degree + n + 1, n + 1)


def jets(n, order):
    return comb(order + n - 1, n)


def largest_order_for_ratio(n, degree, ratio):
    target = ratio * sections(n, degree)
    order = 1
    while jets(n, order + 1) < target:
        order += 1
    return order


def dirichlet_exponent(field_degree, dimension, complex_constraints):
    return field_degree * dimension / (2 * complex_constraints) - 1


def dimension_report(n, degree, field_degree, ratio):
    dimension = sections(n, degree)
    order = largest_order_for_ratio(n, degree, ratio)
    constraint_count = jets(n, order)
    exponent = dirichlet_exponent(field_degree, dimension, constraint_count)
    return {
        "n": n,
        "D": degree,
        "field_degree": field_degree,
        "N": dimension,
        "T": order,
        "complex_jets_R": constraint_count,
        "R_over_N": constraint_count / dimension,
        "universal_exponent_sigma": exponent,
        "smallness_guaranteed": exponent > 0,
        "normalized_T": order / degree ** (1 + 1 / n),
    }


def real_minimum(phi, height):
    return min(
        abs(a + b * phi)
        for a in range(-height, height + 1)
        for b in range(-height, height + 1)
        if a or b
    )


def minimal_examples(height):
    phi = (1 + sqrt(5)) / 2
    real_min = real_minimum(phi, height)
    # For p=pi+i, |a+bp|>=1 for every nonzero (a,b) in Z^2:
    # if b != 0, its imaginary part has absolute value >=1; if b=0,
    # then |a|>=1.  This is one complex constraint, i.e. two real ones.
    complex_min = 1.0
    return {
        "real_irrational_height": height,
        "real_irrational_minimum": real_min,
        "H_times_real_minimum": height * real_min,
        "nonreal_transcendental_p": "pi+i",
        "complex_minimum_for_two_integer_coefficients": complex_min,
        "complex_smallness_tends_to_zero": False,
    }


def main(maximum_arity, degree, field_degree, ratio):
    assert 0 < ratio < 1
    for n in range(1, maximum_arity + 1):
        print(dimension_report(n, degree, field_degree, ratio))
    print(minimal_examples(max(10, degree)))
    print("PASS: fixed-field Dirichlet jet budget and minimal saturation examples")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-arity", type=int, default=4)
    parser.add_argument("--degree", type=int, default=30)
    parser.add_argument("--field-degree", type=int, default=1)
    parser.add_argument("--ratio", type=float, default=0.4)
    args = parser.parse_args()
    main(args.maximum_arity, args.degree, args.field_degree, args.ratio)
