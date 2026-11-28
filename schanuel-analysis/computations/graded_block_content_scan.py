"""Rational block ranks and integral maximal-minor contents."""

from __future__ import annotations

from itertools import combinations, permutations
from math import gcd

import sympy as sp

from degree_filtration_rank_scan import symbolic_matrix


SIGNED_PERMUTATIONS = []
for permutation in permutations(range(4)):
    inversions = sum(
        permutation[left] > permutation[right]
        for left in range(4)
        for right in range(left + 1, 4)
    )
    SIGNED_PERMUTATIONS.append((permutation, -1 if inversions % 2 else 1))


def determinant4(columns: list[list[int]]) -> int:
    return sum(
        sign
        * columns[permutation[0]][0]
        * columns[permutation[1]][1]
        * columns[permutation[2]][2]
        * columns[permutation[3]][3]
        for permutation, sign in SIGNED_PERMUTATIONS
    )


def block_contents(max_additive_degree: int = 6):
    results = {}
    for additive_degree in range(1, max_additive_degree + 1):
        matrix, _, coefficients = symbolic_matrix(
            additive_degree, spectral_base=1, spectral_ratio=2
        )
        width = additive_degree + 1
        output_order = sorted(
            [(degree, parity) for degree in range(width) for parity in range(2)],
            key=lambda item: (sum(item), item[1], item[0]),
        )
        degree_results = []
        for output_degree in range(width):
            rows = [
                output_order.index((output_degree, 0)),
                output_order.index((output_degree, 1)),
            ]
            columns = []
            for column in range(matrix.cols):
                block = [
                    [
                        int(sp.expand(matrix[row, column]).coeff(coefficients[index]))
                        for index in (additive_degree, width + additive_degree)
                    ]
                    for row in rows
                ]
                columns.append(
                    [block[0][0], block[0][1], block[1][0], block[1][1]]
                )
            content = 0
            checked = 0
            for subset in combinations(range(len(columns)), 4):
                determinant = abs(determinant4([columns[index] for index in subset]))
                checked += 1
                if determinant:
                    content = gcd(content, determinant)
                if content == 1:
                    break
            degree_results.append((content, checked))
        results[additive_degree] = degree_results
    return results


if __name__ == "__main__":
    for degree, data in block_contents().items():
        print(f"i={degree}: {data}")
