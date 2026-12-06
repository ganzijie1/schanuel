"""Exact denominator audit for the FACE-2 harmonic Hankel determinant."""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import gcd, lcm


def harmonic(n: int) -> Fraction:
    return sum((Fraction(1, k) for k in range(1, n + 1)), Fraction())


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    work = [row[:] for row in matrix]
    result = Fraction(1)
    size = len(work)
    for column in range(size):
        pivot = next(row for row in range(column, size) if work[row][column])
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            result = -result
        value = work[column][column]
        result *= value
        for j in range(column, size):
            work[column][j] /= value
        for row in range(column + 1, size):
            factor = work[row][column]
            if factor:
                for j in range(column, size):
                    work[row][j] -= factor * work[column][j]
    return result


def audit(order: int) -> dict[str, int]:
    matrix = [
        [Fraction(2) * harmonic(i + j + 2) / (i + j + 3) for j in range(order)]
        for i in range(order)
    ]
    value = determinant(matrix)
    common = 1
    for integer in range(1, 2 * order + 2):
        common = lcm(common, integer)
    cleared = value * common ** (2 * order)
    assert value
    assert cleared.denominator == 1
    return {
        "order": order,
        "reduced_denominator_digits": len(str(value.denominator)),
        "common_bound_digits": len(str(common ** (2 * order))),
        "cleared_content_gcd": gcd(abs(cleared.numerator), common),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-order", type=int, default=16)
    args = parser.parse_args()
    for order in range(1, args.max_order + 1):
        print(audit(order))
    print("PASS: Lambda_d^(2d) D_d is a nonzero integer in every tested order")


if __name__ == "__main__":
    main()

