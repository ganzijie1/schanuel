#!/usr/bin/env python3
"""Audit the all-s diagonal log--Pade seeds in Note 1068.

The checker does not claim the missing intermediate-deficit lift.  It checks
the exact part before that lift: the two honest types at every current
deficit, the closed Pade residual, and the Cauchy interpolation block.
"""

from fractions import Fraction
from math import comb, factorial


def poly_mul(left, right, cutoff):
    answer = [Fraction(0) for _ in range(cutoff)]
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            if i + j < cutoff:
                answer[i + j] += x * y
    return answer


def log_series(cutoff):
    return [Fraction(0)] + [Fraction((-1) ** (k + 1), k)
                            for k in range(1, cutoff)]


def denominator(m, n):
    return [Fraction(comb(n, j) * comb(m, j), comb(m + n, j))
            for j in range(n + 1)]


def determinant(matrix):
    matrix = [list(row) for row in matrix]
    size = len(matrix)
    answer = Fraction(1)
    for column in range(size):
        pivot = next(row for row in range(column, size)
                     if matrix[row][column])
        if pivot != column:
            matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
            answer = -answer
        value = matrix[column][column]
        answer *= value
        matrix[column] = [entry / value for entry in matrix[column]]
        for row in range(column + 1, size):
            multiple = matrix[row][column]
            if multiple:
                matrix[row] = [x - multiple * y
                               for x, y in zip(matrix[row], matrix[column])]
    return answer


def audit(s):
    assert s >= 1
    D = 2 * s + 1
    B = s * s + 3 * s + 1
    order = B + s + 1

    # Every current deficit has the two claimed honest types.
    for d in range(2, D + 1):
        for a, r, v in ((d, 0, 0), (d - 2, 0, 1)):
            assert 0 <= r <= a and a + r + 2 * v <= D

    m, n = B - 1, s
    q = denominator(m, n)
    product = poly_mul(log_series(order), q, order)
    # P is minus the Taylor truncation through degree m.
    p = [-product[k] for k in range(B)]
    residual = product[:]
    for k, value in enumerate(p):
        residual[k] += value
    assert all(residual[k] == 0 for k in range(B + s))
    epsilon = Fraction((-1) ** (B + s + 1)
                       * factorial(B - 1) ** 2 * factorial(s) ** 2,
                       factorial(B + s - 1) * factorial(B + s))
    assert residual[B + s] == epsilon

    # Last-s-coefficient interpolation block.  Its entry is
    # [T^(B+i)] log(1+T) T^(B-s+j).
    cauchy = [[Fraction((-1) ** (s + i - j + 1), s + i - j)
               for j in range(s)] for i in range(s)]
    cauchy_det = determinant(cauchy)
    assert cauchy_det
    return {
        "s": s,
        "B": B,
        "D": D,
        "seed_count": 2 * s,
        "pade_error": epsilon,
        "cauchy_det_sign": 1 if cauchy_det > 0 else -1,
    }


if __name__ == "__main__":
    reports = [audit(s) for s in range(1, 9)]
    for report in reports:
        print(report)
    print("PASS: all stable-page diagonal Pade seeds and Cauchy correction "
          "blocks are exact; the intermediate cross-depth lift remains open")

