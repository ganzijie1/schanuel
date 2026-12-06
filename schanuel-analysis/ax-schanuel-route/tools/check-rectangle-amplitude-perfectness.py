"""Check the exact diagonal determinants of the rectangle amplitude system."""

from __future__ import annotations

import argparse
from math import comb

from flint import fmpz_mat


def check(degree: int):
    determinants = {}
    for weight in range(-degree, degree + 1):
        size = degree - abs(weight) + 1
        nodes = [abs(weight) + 2 * k for k in range(size)]
        matrix = fmpz_mat(
            [[comb(node, order) for node in nodes] for order in range(size)]
        )
        determinant = int(matrix.det())
        expected = 2 ** (size * (size - 1) // 2)
        assert determinant == expected, (degree, weight, determinant, expected)
        determinants[weight] = determinant
    return {
        "L": degree,
        "columns": (degree + 1) ** 2,
        "largest_block": degree + 1,
        "central_determinant": determinants[0],
        "all_blocks_nonzero": all(determinants.values()),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-degree", type=int, default=12)
    args = parser.parse_args()
    for degree in range(args.max_degree + 1):
        print(check(degree), flush=True)
    print("rectangle amplitude perfectness checks passed")


if __name__ == "__main__":
    main()
