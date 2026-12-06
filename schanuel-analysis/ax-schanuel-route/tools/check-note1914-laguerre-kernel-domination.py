#!/usr/bin/env python3
"""Checks the explicit inequalities and finite shadows used in Note 1914."""

from decimal import Decimal, getcontext
from itertools import combinations
from math import comb, factorial


getcontext().prec = 80


def derangements(limit):
    values = [0] * (limit + 1)
    values[0] = 1
    if limit:
        values[1] = 0
    for n in range(2, limit + 1):
        values[n] = (n - 1) * (values[n - 1] + values[n - 2])
    return values


def bareiss(matrix):
    a = [row[:] for row in matrix]
    n = len(a)
    sign, previous = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = next((i for i in range(k + 1, n) if a[i][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        current = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * current
                           - a[i][k] * a[k][j]) // previous
        previous = current
    return sign * a[-1][-1]


def eta_upper(scale):
    n = Decimal(scale)
    e = Decimal(1).exp()
    return (e ** (Decimal(1) + Decimal(8) / Decimal(59))
            * Decimal(4 * scale + 1)
            * (Decimal(2) ** (63 * scale - 1))
            / (Decimal(2 * scale + 1) ** (59 * scale)))


def check_asymptotic_bound():
    c = Decimal(2) ** 63 / Decimal(3) ** 59
    assert c < Decimal("6.53e-10")
    assert eta_upper(1) < Decimal("5.1e-9")
    previous = eta_upper(1)
    for scale in range(2, 31):
        current = eta_upper(scale)
        assert current < previous
        previous = current


def check_actual_first_scale_minors():
    # Exact finite shadow of (4.2): all maximal minors in a smaller prefix,
    # plus every solid minor in the complete N=1 block.
    scale = 1
    length, g, h, offset = 59, 4, 2, 58
    size = g + 1
    ders = derangements(offset + length + 2 * size + h)

    def moment(index):
        return sum(comb(h, ell) * ders[index + ell]
                   for ell in range(h + 1))

    for order in range(1, size + 1):
        for row_start in range(size - order + 1):
            for column_start in range(length - order + 1):
                matrix = [[moment(offset + row_start + column_start + i + j)
                           for j in range(order)] for i in range(order)]
                assert bareiss(matrix) > 0

    columns = [[moment(offset + i + j) for i in range(size)]
               for j in range(13)]
    for chosen in combinations(range(13), size):
        matrix = [[columns[j][i] for j in chosen] for i in range(size)]
        assert bareiss(matrix) > 0


def check_beta_factor_count():
    for scale in range(1, 20):
        h, q = 2 * scale, 59 * scale - 1
        ratio_denominator = 1
        for value in range(h + 1, q + h + 2):
            ratio_denominator *= value
        assert ratio_denominator >= (h + 1) ** (q + 1)
        assert factorial(h) * 1 == factorial(q + h + 1) // ratio_denominator


if __name__ == "__main__":
    check_asymptotic_bound()
    check_actual_first_scale_minors()
    check_beta_factor_count()
    print("Note 1914 Laguerre-kernel domination: PASS")
