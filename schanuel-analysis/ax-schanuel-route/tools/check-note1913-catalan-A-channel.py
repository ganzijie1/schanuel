#!/usr/bin/env python3
"""Exact audit for Note 1913's Catalan A-channel ledger."""

from itertools import combinations
from math import comb, factorial

import sympy as sp


DERANGEMENT = [1, 0]
for n in range(2, 80):
    DERANGEMENT.append((n - 1) * (DERANGEMENT[-1] + DERANGEMENT[-2]))


def g_moment(h, n):
    return sum(comb(h, ell) * DERANGEMENT[n + ell]
               for ell in range(h + 1))


def determinant(matrix):
    size = len(matrix)
    return int(sp.polys.matrices.DomainMatrix.from_list_sympy(
        size, size, matrix
    ).det())


def casoratian(g, h, a, nodes):
    return determinant([
        [g_moment(h, a + k + node) for node in nodes]
        for k in range(g + 1)
    ])


def vp(value, prime=2):
    value = abs(int(value))
    answer = 0
    while value and value % prime == 0:
        value //= prime
        answer += 1
    return answer


def main():
    # Smallest sign failures, including one with h=1.
    assert casoratian(1, 0, 0, (0, 1)) == 1
    assert casoratian(1, 0, 0, (1, 2)) == -1
    assert casoratian(2, 1, 0, (0, 1, 2)) == 24
    assert casoratian(2, 1, 0, (1, 2, 3)) == -24

    # Exact Laguerre norm product at q=0, its divisor for all tested q,
    # positivity for even q, and the resulting 2-adic lower bound.
    for g in range(7):
        for h in range(6):
            norm_product = 1
            for r in range(g + 1):
                norm_product *= factorial(r) * factorial(h + r)
            assert casoratian(g, h, 0, tuple(range(g + 1))) == norm_product
            for q in range(9):
                value = casoratian(g, h, q, tuple(range(g + 1)))
                assert value % norm_product == 0
                if q % 2 == 0:
                    assert value > 0
                chebyshev_power = g * (g - 1) // 2
                assert (
                    vp((2**chebyshev_power) * value)
                    >= chebyshev_power + vp(norm_product)
                )

    # Every entry contains h!, hence every Casoratian contains (h!)^(g+1).
    for g in range(5):
        for h in range(6):
            divisor = factorial(h) ** (g + 1)
            for nodes in combinations(range(9), g + 1):
                assert casoratian(g, h, 2, nodes) % divisor == 0

    # Complete arbitrary-Ferrers zero audit in the stated finite window.
    for g in range(1, 5):
        for h in range(5):
            for a in range(4):
                for nodes in combinations(range(11), g + 1):
                    assert casoratian(g, h, a, nodes) != 0

    print("Note 1913 Catalan A-channel ledger: PASS")


if __name__ == "__main__":
    main()
