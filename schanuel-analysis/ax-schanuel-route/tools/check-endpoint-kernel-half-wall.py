"""Audit the separated endpoint kernel and the half-wall cutoff in Note 1104."""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations
from math import ceil, comb, factorial

import sympy as sp


def hankel_formula(size: int, shift: int) -> Fraction:
    sign = -1 if size * (size - 1) // 2 % 2 else 1
    numerator = sign
    denominator = 1
    for index in range(size):
        numerator *= factorial(index)
        denominator *= factorial(shift + size + index - 1)
    return Fraction(numerator, denominator)


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--size", type=int, default=7)
    args = parser.parse_args()

    x, y = sp.symbols("x y")
    order = args.size + 3
    a_series = sum(y**j / sp.factorial(j + 1) for j in range(order))
    kernel = sp.expand((1 + x) ** 2 * a_series)
    for h in range(3):
        for j in range(args.size):
            assert kernel.coeff(x, h).coeff(y, j) == sp.Rational(
                comb(2, h), factorial(j + 1)
            )
            assert (h + j, h + 2 * j) == (h + j, 2 * (h + j) - h)

    for size in range(1, args.size + 1):
        for shift in range(args.size + 1):
            matrix = sp.Matrix(
                [
                    [sp.Rational(1, factorial(shift + i + j)) for j in range(size)]
                    for i in range(size)
                ]
            )
            assert matrix.det() == sp.Rational(hankel_formula(size, shift))

    maximum_index = min(args.size, 7)
    for size in range(1, min(4, maximum_index) + 1):
        expected_sign = -1 if size * (size - 1) // 2 % 2 else 1
        for rows in combinations(range(maximum_index + 1), size):
            for columns in combinations(range(maximum_index + 1), size):
                matrix = sp.Matrix(
                    [
                        [sp.Rational(1, factorial(row + column)) for column in columns]
                        for row in rows
                    ]
                )
                assert expected_sign * matrix.det() > 0

    varying_examples = []
    for s in range(1, args.size + 1):
        n = s
        cutoffs = [max(0, ceil((n - 1 + b - s) / 2)) for b in range(ceil(n / 2))]
        if len(set(cutoffs)) > 1:
            varying_examples.append((s, cutoffs))
    assert not varying_examples or varying_examples[0] == (5, [0, 0, 1])

    print(f"endpoint kernel and Hankel formula: passed through size {args.size}")
    if varying_examples:
        print(f"first varying finite-wall cutoff: s={varying_examples[0][0]} "
              f"ell0={varying_examples[0][1]}")


if __name__ == "__main__":
    main()
