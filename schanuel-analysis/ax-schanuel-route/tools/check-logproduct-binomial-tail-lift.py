#!/usr/bin/env python3
"""Verify the universal two-layer binomial tail identity from note 68."""

from __future__ import annotations

import argparse
from math import comb, factorial


def falling_factorial(n: int, order: int) -> int:
    if n < order:
        return 0
    return factorial(n) // factorial(n - order)


def coefficient(boundary_degree: int, layer: int) -> tuple[int, int]:
    if layer < boundary_degree:
        return 0, 0
    degree = layer - boundary_degree
    value = (-1) ** degree * comb(layer - 1, boundary_degree - 1)
    return value, degree


def check(b: int) -> dict[str, int]:
    constant = factorial(2 * b) // factorial(b - 2)
    for c in range(1, 2 * b + 3):
        high_value, high_degree = coefficient(c, 2 * b + 1)
        low_value, low_degree = coefficient(c, b - 1)
        differentiated = high_value * falling_factorial(
            high_degree, b + 2
        )
        differentiated_degree = high_degree - (b + 2)
        if differentiated == 0:
            assert low_value == 0
            continue
        assert differentiated_degree == low_degree
        assert differentiated == (-1) ** b * constant * low_value
    return {"b": b, "constant": constant, "tails_checked": 2 * b + 2}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-b", type=int, default=20)
    args = parser.parse_args()
    for b in range(2, args.max_b + 1):
        print(check(b))


if __name__ == "__main__":
    main()
