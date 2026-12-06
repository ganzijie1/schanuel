#!/usr/bin/env python3
"""Exact audit of Note 1979's defect-layer and Young-edge obstructions."""

from fractions import Fraction
from itertools import product
from math import comb, prod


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


def weight(partition, N):
    m, D, C = 4 * N - 3, 114 * N, 62 * N + 4
    h = hook_product(partition)
    return Fraction(
        generalized_pochhammer(-m, partition) ** 2
        * generalized_pochhammer(D + 4, partition),
        generalized_pochhammer(D + 3, partition)
        * generalized_pochhammer(C, partition)
        * h * h,
    )


def partitions_in_box(length, width):
    for entries in product(range(width + 1), repeat=length):
        if all(entries[i] >= entries[i + 1] for i in range(length - 1)):
            yield entries


def det_bareiss(matrix):
    a = [row[:] for row in matrix]
    previous = 1
    sign = 1
    for k in range(len(a) - 1):
        if a[k][k] == 0:
            pivot = next(i for i in range(k + 1, len(a)) if a[i][k])
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        current = a[k][k]
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                a[i][j] = (a[i][j] * current - a[i][k] * a[k][j]) // previous
        previous = current
    return sign * a[-1][-1]


def check_first_layer_threshold():
    for N in range(1, 31):
        m, D, C = 4 * N - 3, 114 * N, 62 * N + 4
        direct = weight((1, 0, 0, 0), N) / weight((0, 0, 0, 0), N)
        formula = Fraction(m * m * (D + 4), (D + 3) * C)
        assert direct == formula
        assert (direct < 1) == (N <= 5)


def check_young_edge_threshold():
    for N in range(1, 31):
        m, D, C = 4 * N - 3, 114 * N, 62 * N + 4
        direct = weight((m, m, m, 1), N) / weight((m, m, m, 0), N)
        formula = Fraction(m * m * (D + 1), D * (C - 3))
        assert direct == formula
        assert (direct < 1) == (N <= 5)


def check_small_layer_sums():
    for N in range(1, 7):
        m = 4 * N - 3
        layers = {}
        for partition in partitions_in_box(4, m):
            layers.setdefault(sum(partition), Fraction(0))
            layers[sum(partition)] += weight(partition, N)
        assert (layers[0] > layers[1]) == (N <= 5)
        normalized = sum((-1) ** q * value for q, value in layers.items())
        assert normalized > 0


def check_full_sign_scan():
    # Cauchy--Binet/Andreief evaluates the full four-particle sum as this
    # 4-by-4 moment determinant; no partition enumeration is needed.
    for N in range(1, 101):
        n, K, B = 4 * N, 66 * N, 118 * N
        moments = []
        for power in range(7):
            total = 0
            falling = 1
            for k in range(n + 1):
                if k:
                    falling *= K - k + 1
                total += ((-1) ** k * comb(n, k) ** 2 * falling
                          * (B - k) * k ** power)
            moments.append(total)
        determinant = det_bareiss(
            [[moments[i + j] for j in range(4)] for i in range(4)]
        )
        endpoint_sign = (-1) ** sum(range(n - 3, n + 1))
        assert endpoint_sign * determinant > 0


if __name__ == "__main__":
    check_first_layer_threshold()
    check_young_edge_threshold()
    check_small_layer_sums()
    check_full_sign_scan()
    print("Note 1979 defect-layer no-go audit: PASS")

