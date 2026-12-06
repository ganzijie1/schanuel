#!/usr/bin/env python3
"""Exact counterexample to pointwise positivity in Note 1979."""

from fractions import Fraction
from itertools import product
from math import prod


def rising(a, length):
    return prod(a + j for j in range(length))


def generalized_pochhammer(a, partition):
    return prod(rising(a - j, part) for j, part in enumerate(partition))


def hook_product(partition):
    answer = 1
    for i, row in enumerate(partition):
        for j in range(row):
            answer *= row - j + sum(other > j for other in partition[i + 1:])
    return answer


def determinant(matrix):
    matrix = [[Fraction(value) for value in row] for row in matrix]
    answer = Fraction(1)
    for column in range(len(matrix)):
        pivot = next(row for row in range(column, len(matrix))
                     if matrix[row][column])
        if pivot != column:
            matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
            answer = -answer
        value = matrix[column][column]
        answer *= value
        for row in range(column + 1, len(matrix)):
            multiplier = matrix[row][column] / value
            for j in range(column + 1, len(matrix)):
                matrix[row][j] -= multiplier * matrix[column][j]
    return answer


def schur(partition, eigenvalues):
    d = len(eigenvalues)
    numerator = determinant([
        [eigenvalues[j] ** (partition[i] + d - 1 - i) for j in range(d)]
        for i in range(d)])
    denominator = determinant([
        [eigenvalues[j] ** (d - 1 - i) for j in range(d)]
        for i in range(d)])
    return numerator / denominator


def kernel(m, D, eigenvalues):
    d = len(eigenvalues)
    answer = Fraction(0)
    for partition in product(range(m + 1), repeat=d):
        if not all(partition[j] >= partition[j + 1] for j in range(d - 1)):
            continue
        coefficient = Fraction(
            generalized_pochhammer(-m, partition) ** 2
            * generalized_pochhammer(D + d, partition),
            generalized_pochhammer(d, partition) ** 2
            * generalized_pochhammer(D + d - 1, partition))
        answer += (coefficient
                   * schur(partition, [-value for value in eigenvalues])
                   / hook_product(partition))
    return answer


def check_counterexample():
    eigenvalues = [Fraction(31, 50), Fraction(12, 25),
                   Fraction(23, 25), Fraction(1, 50)]
    value = kernel(5, 228, eigenvalues)
    assert value < 0
    assert abs(float(value) + 0.1371640786978694) < 1e-14


if __name__ == "__main__":
    check_counterexample()
    print("Note 1979 matrix-beta integrand no-go: PASS")
