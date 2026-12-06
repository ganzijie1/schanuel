#!/usr/bin/env python3
"""Formula audits for Note 1564; the note's results are proved symbolically."""

from __future__ import annotations

from argparse import ArgumentParser
from fractions import Fraction
from functools import reduce
from math import comb, factorial, gcd, lcm

from flint import fmpz_mat


def principal_row(n: int, r: int) -> tuple[list[int], list[tuple[int, int]], int]:
    """The fully scaled integral A-row for s=m=n."""
    Ln = 1
    for value in range(1, n + 1):
        Ln = lcm(Ln, value)
    max_a = n - r - 1
    labels = [(k, ell) for k in range(n + 1) for ell in range(1, n)]
    entries: dict[tuple[int, int], int] = {}
    for k in range(n + 1):
        series = [Fraction(1)] + [Fraction(0)] * max_a
        for u in range(n + 1):
            if u == k:
                continue
            factor = [
                Fraction(
                    (-1) ** a * comb(n + a - 1, a),
                    (k - u) ** (n + a),
                )
                for a in range(max_a + 1)
            ]
            series = [
                sum(series[degree - a] * factor[a] for a in range(degree + 1))
                for degree in range(max_a + 1)
            ]
        scale = factorial(n) ** n * Ln ** max_a
        for ell in range(1, n):
            if ell <= n - r:
                value = series[n - r - ell] * scale
                assert value.denominator == 1
                entries[k, ell] = value.numerator
            else:
                entries[k, ell] = 0
    row = [entries[label] for label in labels]
    content = reduce(gcd, (abs(value) for value in row))
    return row, labels, content


def check_principal_family(through_n: int) -> None:
    for n in range(3, through_n + 1):
        R = n // 2
        k0 = n // 2
        primitive = []
        common_labels = None
        diagonal_bounds = []
        for r in range(1, R + 1):
            row, labels, content = principal_row(n, r)
            common_labels = labels
            primitive.append([value // content for value in row])
            Ln = 1
            for value in range(1, n + 1):
                Ln = lcm(Ln, value)
            endpoint = abs(row[labels.index((0, n - r))])
            central = abs(row[labels.index((k0, n - r))])
            assert endpoint == Ln ** (n - r - 1)
            assert central == comb(n, k0) ** n * endpoint
            assert content <= endpoint and endpoint % content == 0
            primitive_central = central // content
            assert primitive_central >= comb(n, k0) ** n
            diagonal_bounds.append(primitive_central)
        assert common_labels is not None
        columns = [common_labels.index((k0, n - j)) for j in range(1, R + 1)]
        square = fmpz_mat([
            [primitive[r][column] for column in columns]
            for r in range(R)
        ])
        for r in range(R):
            for j in range(r):
                assert square[r, j] == 0
        determinant = abs(int(square.det()))
        assert determinant == reduce(lambda x, y: x * y, diagonal_bounds, 1)
        assert determinant >= comb(n, k0) ** (n * R)
        assert comb(n, k0) * (n + 1) >= 2 ** n


def primitive_integer_vector(values: list[int]) -> list[int]:
    content = reduce(gcd, (abs(value) for value in values if value))
    return [value // content for value in values]


def check_direct_sums() -> None:
    # X=Y/d in primitive homogeneous coordinates.  Repeating blocks neither
    # changes the denominator nor the projective coefficient height.
    examples = [
        ([[2, -3], [5, 7]], 11),
        ([[6, 10, -14]], 9),
        ([[1, 0], [0, 1]], 17),
    ]
    for matrix, denominator in examples:
        flattened = [value for row in matrix for value in row]
        base = primitive_integer_vector(flattened + [denominator])
        base_max = max(abs(value) for value in base)
        for count in range(1, 8):
            block = []
            rows, columns = len(matrix), len(matrix[0])
            for block_row in range(count):
                for i in range(rows):
                    row = [0] * (count * columns)
                    for j in range(columns):
                        row[block_row * columns + j] = matrix[i][j]
                    block.append(row)
            repeated = [value for row in block for value in row]
            projective = primitive_integer_vector(repeated + [denominator])
            assert max(abs(value) for value in projective) == base_max
            # The same single denominator clears every block.
            assert all((denominator * Fraction(value, denominator)).denominator == 1
                       for value in repeated)


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--through-n", type=int, default=18)
    args = parser.parse_args()
    check_principal_family(args.through_n)
    check_direct_sums()
    print("PASS: endpoint and central coordinates lie in each complete primitive row")
    print("PASS: the selected primitive principal-part minor is triangular and cubic-high")
    print("PASS: rational block direct sums retain one denominator and one projective height")


if __name__ == "__main__":
    main()
