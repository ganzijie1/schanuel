#!/usr/bin/env python3
"""Checks Note 1915: full-tail STP bounds and Chebyshev TN shadows."""

from decimal import Decimal, getcontext
from itertools import combinations
from math import comb, factorial

import sympy as sp


getcontext().prec = 80
x = sp.symbols("x")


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


def check_kernel_bounds():
    first = (Decimal(444) * Decimal(comb(63, 20))
             / Decimal(factorial(22)))
    assert first < Decimal("0.00533")

    def coarse(scale):
        return (Decimal(300 * 44 * scale)
                * Decimal(2) ** (63 * scale - 1)
                / Decimal(factorial(19 * scale + 1)))

    assert coarse(2) < Decimal("5.6e-5")
    previous = coarse(2)
    for scale in range(3, 12):
        current = coarse(scale)
        assert current < previous
        previous = current


def coefficient_matrix(kind, parity, size):
    matrix = []
    for row in range(size):
        degree = 2 * row + parity
        polynomial = (sp.chebyshevt(degree, x) if kind == "T"
                      else sp.chebyshevu(degree, x))
        polynomial = sp.Poly(polynomial, x)
        matrix.append([
            abs(int(polynomial.coeff_monomial(x ** (2 * column + parity))))
            for column in range(size)
        ])
    return matrix


def check_chebyshev_tn_shadow():
    size = 8
    for kind in ("T", "U"):
        for parity in (0, 1):
            matrix = coefficient_matrix(kind, parity, size)
            for order in range(1, 5):
                for rows in combinations(range(size), order):
                    for columns in combinations(range(size), order):
                        minor = bareiss([
                            [matrix[i][j] for j in columns] for i in rows
                        ])
                        assert minor >= 0


def derangements(limit):
    values = [0] * (limit + 1)
    values[0] = 1
    if limit:
        values[1] = 0
    for n in range(2, limit + 1):
        values[n] = (n - 1) * (values[n - 1] + values[n - 2])
    return values


def check_mixed_sign_witnesses():
    ders = derangements(80)
    h, c_parameter = 2, 15

    def moment(index):
        return sum(comb(h, ell) * ders[index + ell]
                   for ell in range(h + 1))

    for kind, degrees in (("T", (0, 3)), ("U", (1, 4))):
        rows = []
        for degree in degrees:
            polynomial = (sp.chebyshevt(degree, x) if kind == "T"
                          else sp.chebyshevu(degree - 1, x))
            rows.append(sp.Poly(polynomial, x))
        signs = set()
        for intermediate in combinations(range(max(degrees) + 1), 2):
            connection = bareiss([
                [int(row.coeff_monomial(x ** exponent))
                 for exponent in intermediate] for row in rows
            ])
            if connection == 0:
                continue
            endpoint = bareiss([
                [(-1) ** (m + c_parameter - 1 - exponent)
                 * moment(m + c_parameter - 1 - exponent)
                 for m in (0, 1)]
                for exponent in intermediate
            ])
            if endpoint:
                signs.add(1 if connection * endpoint > 0 else -1)
        assert signs == {-1, 1}


if __name__ == "__main__":
    check_kernel_bounds()
    check_chebyshev_tn_shadow()
    check_mixed_sign_witnesses()
    print("Note 1915 full-tail Chebyshev interface: PASS")
