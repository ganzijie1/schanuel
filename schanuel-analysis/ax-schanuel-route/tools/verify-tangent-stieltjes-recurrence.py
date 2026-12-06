#!/usr/bin/env python3
"""Exact checks for the tangent Stieltjes kernel and its power array."""

from __future__ import annotations

import argparse
import itertools
from fractions import Fraction


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    work = [row[:] for row in matrix]
    result = Fraction(1)
    for column in range(len(work)):
        pivot = next((row for row in range(column, len(work)) if work[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            result = -result
        value = work[column][column]
        result *= value
        for j in range(column, len(work)):
            work[column][j] /= value
        for row in range(column + 1, len(work)):
            multiple = work[row][column]
            if not multiple:
                continue
            for j in range(column, len(work)):
                work[row][j] -= multiple * work[column][j]
    return result


def tangent_coefficients(maximum: int) -> list[Fraction]:
    """Coefficients of tan(sqrt(s)/2)/(sqrt(s)/2)."""
    coefficients = [Fraction(1)]
    for degree in range(1, maximum + 1):
        convolution = sum(
            coefficients[left] * coefficients[degree - 1 - left]
            for left in range(degree)
        )
        coefficients.append(convolution / (4 * (2 * degree + 1)))
    return coefficients


def power_table(maximum_power: int, maximum_degree: int) -> list[list[Fraction]]:
    base = tangent_coefficients(maximum_degree)
    table = [[Fraction(0)] * (maximum_degree + 1) for _ in range(maximum_power + 1)]
    table[0][0] = Fraction(1)
    for power in range(1, maximum_power + 1):
        for degree in range(maximum_degree + 1):
            table[power][degree] = sum(
                table[power - 1][left] * base[degree - left]
                for left in range(degree + 1)
            )
    return table


def verify_recurrence(maximum_power: int, maximum_degree: int) -> int:
    table = power_table(maximum_power + 1, maximum_degree)
    checked = 0
    for power in range(1, maximum_power + 1):
        for degree in range(maximum_degree + 1):
            previous_degree = Fraction(0) if degree == 0 else table[power + 1][degree - 1]
            assert (2 * degree + power) * table[power][degree] == (
                power * table[power - 1][degree] + Fraction(power, 4) * previous_degree
            )
            checked += 1
    return checked


def verify_hankel(maximum_degree: int, maximum_minor: int) -> dict[str, int]:
    moments = tangent_coefficients(2 * maximum_degree)
    checked = 0
    for size in range(1, maximum_minor + 1):
        for rows in itertools.combinations(range(maximum_degree + 1), size):
            for columns in itertools.combinations(range(maximum_degree + 1), size):
                minor = determinant([[moments[i + j] for j in columns] for i in rows])
                assert minor > 0, (rows, columns, minor)
                checked += 1
    return {"strict_generalized_hankel_minors": checked}


def search_power_array_minors(
    maximum_degree: int, maximum_power: int, maximum_minor: int
) -> dict[str, object]:
    """Search total positivity of V[a,k]=[s^a]g(s)^k; this is diagnostic only."""
    table = power_table(maximum_power, maximum_degree)
    checked = 0
    for size in range(1, maximum_minor + 1):
        for degrees in itertools.combinations(range(maximum_degree + 1), size):
            for powers in itertools.combinations(range(1, maximum_power + 1), size):
                minor = determinant([[table[k][a] for k in powers] for a in degrees])
                checked += 1
                if minor <= 0:
                    return {
                        "power_array_minors_checked": checked,
                        "first_nonpositive_minor": {
                            "degrees": degrees,
                            "powers": powers,
                            "determinant": str(minor),
                        },
                    }
    return {"power_array_minors_checked": checked, "first_nonpositive_minor": None}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, default=8)
    parser.add_argument("--power", type=int, default=10)
    parser.add_argument("--minor", type=int, default=4)
    args = parser.parse_args()
    print({"recurrences_checked": verify_recurrence(args.power, args.degree)})
    print(verify_hankel(args.degree, args.minor))
    print(search_power_array_minors(args.degree, args.power, args.minor))
