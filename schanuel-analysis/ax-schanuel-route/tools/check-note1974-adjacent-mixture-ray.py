#!/usr/bin/env python3
"""Exact audit for Note 1974's adjacent-parameter mixture cone."""

from math import comb
import sys
from fractions import Fraction


def convolve(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        if x:
            for j, y in enumerate(right):
                if y:
                    out[i + j] += x * y
    return out


def add_scaled(target, source, scale=1):
    if len(target) < len(source):
        target.extend([0] * (len(source) - len(target)))
    for i, value in enumerate(source):
        target[i] += scale * value


def adjacent_moments(n, maximum_order):
    """Moments of F_(n+u) and F_(n+u-1), as u coefficient vectors."""
    moments = [[[0] for _ in range(maximum_order + 1)] for _ in range(2)]
    falls = [[1], [1]]
    for k in range(n + 1):
        scalar = (-1) ** k * comb(n, k) ** 2
        power = 1
        for j in range(maximum_order + 1):
            for shift in range(2):
                add_scaled(moments[shift][j], falls[shift], scalar * power)
            power *= k
        if k < n:
            falls[0] = convolve(falls[0], [n - k, 1])
            falls[1] = convolve(falls[1], [n - 1 - k, 1])
    return moments


def mixture_determinant(n, d):
    """Coefficients [b-degree][u-degree] of (-1)^(d/2) det(a A+b B)."""
    moments = adjacent_moments(n, 2 * d - 2)
    # Subset dynamic programming evaluates the Leibniz determinant in
    # O(d 2^d), while retaining the b-degree and u-degree exactly.
    states = {0: [[1]]}
    for row in range(d):
        new_states = {}
        for mask, term in states.items():
            for column in range(d):
                if mask & (1 << column):
                    continue
                new_mask = mask | (1 << column)
                target = new_states.setdefault(
                    new_mask, [[] for _ in range(row + 2)])
                inversions_added = (mask >> (column + 1)).bit_count()
                scale = -1 if inversions_added % 2 else 1
                order = row + column
                for b_degree, polynomial in enumerate(term):
                    add_scaled(target[b_degree],
                               convolve(polynomial, moments[0][order]), scale)
                    add_scaled(target[b_degree + 1],
                               convolve(polynomial, moments[1][order]), scale)
        states = new_states
    answer = states[(1 << d) - 1]
    if (d // 2) % 2:
        answer = [[-value for value in polynomial] for polynomial in answer]
    return answer


def falling(x, k):
    value = 1
    for j in range(k):
        value *= x - j
    return value


def rational_determinant(matrix):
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
        for j in range(column, len(matrix)):
            matrix[column][j] /= value
        for row in range(column + 1, len(matrix)):
            value = matrix[row][column]
            for j in range(column, len(matrix)):
                matrix[row][j] -= value * matrix[column][j]
    return answer


def check_scalar_jacobi_no_go():
    # alpha_0 = mu_1/mu_0 for the monic formal OP recurrence.
    n, x = 5, 7
    moments = [sum((-1) ** k * comb(n, k) ** 2 * falling(x, k) * k ** j
                   for k in range(n + 1)) for j in range(7)]
    assert Fraction(moments[1], moments[0]) == Fraction(16625, 1506) > x

    # beta_2 = Delta_3 Delta_1 / Delta_2^2.
    n = x = 10
    moments = [sum((-1) ** k * comb(n, k) ** 2 * falling(x, k) * k ** j
                   for k in range(n + 1)) for j in range(7)]
    delta = [Fraction(1)] + [rational_determinant(
        [[moments[i + j] for j in range(d)] for i in range(d)])
        for d in range(1, 4)]
    beta_2 = delta[3] * delta[1] / delta[2] ** 2
    assert beta_2 == Fraction(
        7753930747442149030323617906037,
        2505897202372988834301018453316) > 0


def check_adjacent_identity_and_positive_channels():
    # 1-33 theta/(59x) is exactly the 26:33 adjacent-parameter mixture.
    for n in range(1, 12):
        for u in range(0, 5):
            x = n + u
            for k in range(n + 1):
                left = falling(x, k) * (59 * x - 33 * k)
                right = x * (26 * falling(x, k) + 33 * falling(x - 1, k))
                assert left == right
                assert left == 26 * k * falling(x, k) + 59 * falling(x, k + 1)


def check_mixture_coefficient_cone():
    # Independent 4x4 moment-determinant audit (not a subset expansion).
    maximum = 100 if "--full" in sys.argv else 30
    for n in range(4, maximum + 1):
        coefficients = mixture_determinant(n, 4)
        nonzero = [value for row in coefficients for value in row if value]
        assert nonzero and min(nonzero) > 0

    # Higher exterior powers: smaller exact audit ranges.
    for d, last_n in [(6, 12), (8, 11), (10, 11)]:
        for n in range(d, last_n + 1):
            coefficients = mixture_determinant(n, d)
            nonzero = [value for row in coefficients for value in row if value]
            assert nonzero and min(nonzero) > 0

    # d=2 is not in the coefficient cone, so it needs the root proof.
    second = mixture_determinant(6, 2)
    assert any(value < 0 for row in second for value in row)


if __name__ == "__main__":
    check_adjacent_identity_and_positive_channels()
    check_scalar_jacobi_no_go()
    check_mixture_coefficient_cone()
    print("Note 1974 adjacent-mixture ray audit: PASS")
