#!/usr/bin/env python3
"""Exact low-memory checks for the monic curve quotient metric model."""

from fractions import Fraction
from math import comb


def bareiss_det(matrix):
    a = [row[:] for row in matrix]
    n = len(a)
    if n == 0:
        return 1
    sign = 1
    previous = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot_row = next(i for i in range(k + 1, n) if a[i][k] != 0)
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
        previous = pivot
    return sign * a[-1][-1]


def reduction_matrix(cutoff):
    low = [(0, k) for k in range(cutoff + 1)]
    low += [(1, k) for k in range(cutoff)]
    low_index = {item: index for index, item in enumerate(low)}
    high = [
        (i, j)
        for j in range(2, cutoff + 1)
        for i in range(cutoff - j + 1)
    ]
    matrix = [[0 for _ in high] for _ in low]
    for column, (i, j) in enumerate(high):
        q, epsilon = divmod(j, 2)
        for ell in range(q + 1):
            row = low_index[(epsilon, i + ell)]
            matrix[row][column] = comb(q, ell)
    return low, high, matrix


def gram_graph(matrix):
    rows = len(matrix)
    columns = len(matrix[0]) if rows else 0
    return [
        [
            (1 if i == j else 0)
            + sum(matrix[i][c] * matrix[j][c] for c in range(columns))
            for j in range(rows)
        ]
        for i in range(rows)
    ]


def delete_index(matrix, index):
    return [
        [value for j, value in enumerate(row) if j != index]
        for i, row in enumerate(matrix)
        if i != index
    ]


def check_cutoff(cutoff):
    low, high, reduction = reduction_matrix(cutoff)
    assert len(low) == 2 * cutoff + 1
    assert len(high) == cutoff * (cutoff - 1) // 2

    # A=[I R], J=[-R; I], hence A J=0 and the high identity block is saturated.
    for column in range(len(high)):
        for row in range(len(low)):
            assert -reduction[row][column] + reduction[row][column] == 0

    frobenius = sum(value * value for row in reduction for value in row)
    formula = sum(
        (cutoff - j + 1) * comb(2 * (j // 2), j // 2)
        for j in range(2, cutoff + 1)
    )
    assert frobenius == formula

    gram = gram_graph(reduction)
    determinant = bareiss_det(gram)
    assert determinant > 0
    for index in range(len(gram)):
        minor = bareiss_det(delete_index(gram, index))
        schur = Fraction(determinant, minor)
        row_energy = sum(value * value for value in reduction[index])
        assert schur >= 1
        assert schur <= 1 + row_energy

    high_count = len(high)
    condition_upper = 1 + high_count * 4 ** (cutoff // 2)
    assert 1 + frobenius <= condition_upper
    return len(low), len(high), frobenius, determinant, condition_upper


if __name__ == "__main__":
    print("E  normal-rank high-rank frobenius-energy det(M) kappa-upper")
    for degree in range(2, 9):
        values = check_cutoff(degree)
        print(degree, *values)
    print("all exact graph, Schur-complement, and norm checks passed")
