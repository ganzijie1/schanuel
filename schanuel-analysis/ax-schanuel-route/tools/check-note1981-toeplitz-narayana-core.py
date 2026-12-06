#!/usr/bin/env python3
"""Exact audit of Note 1981's Toeplitz/Narayana square identity."""

from itertools import product
from math import comb, prod

import sympy as sp


def rising(a, k):
    return prod(a + j for j in range(k))


def generalized_pochhammer(a, partition):
    return prod(rising(a - i, row) for i, row in enumerate(partition))


def hook_product(partition):
    answer = 1
    for i, row in enumerate(partition):
        for j in range(row):
            answer *= row - j + sum(other > j for other in partition[i + 1:])
    return answer


def partitions_in_box(length, width):
    for entries in product(range(width + 1), repeat=length):
        if all(entries[i] >= entries[i + 1] for i in range(length - 1)):
            yield entries


def schur_transpose_at_ones(partition, m):
    # (-m)_lambda / h_lambda = (-1)^|lambda| s_(lambda')(1^m).
    return abs(generalized_pochhammer(-m, partition)) // hook_product(partition)


def toeplitz_coefficient(m, k):
    if (k + m) % 2:
        return 0
    j = (k + m) // 2
    if not 0 <= j <= m:
        return 0
    return (-1) ** (m - j) * comb(m, j)


def narayana_center(m):
    if m % 2 == 0:
        r = m // 2
        return comb(2 * r, r) ** 2 - comb(2 * r, r - 1) ** 2
    r = (m - 1) // 2
    lower = comb(2 * r + 1, r - 1) if r else 0
    return comb(2 * r + 1, r) ** 2 - comb(2 * r + 1, r) * lower


def check_identity():
    for m in range(1, 13):
        schur_sum = 0
        for partition in partitions_in_box(4, m):
            dimension = schur_transpose_at_ones(partition, m)
            schur_sum += (-1) ** sum(partition) * dimension ** 2
        matrix = sp.Matrix([
            [toeplitz_coefficient(m, i - j) for j in range(4)]
            for i in range(4)
        ])
        expected = narayana_center(m) ** 2
        assert schur_sum == matrix.det() == expected
        assert expected > 0


if __name__ == "__main__":
    check_identity()
    print("Note 1981 Toeplitz/Narayana core audit: PASS")

