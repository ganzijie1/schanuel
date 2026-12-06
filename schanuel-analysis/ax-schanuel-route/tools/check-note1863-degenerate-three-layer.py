#!/usr/bin/env python3
"""Exact audits for Note 1863; the all-D statement is proved in the note."""

from math import comb, factorial

import sympy as sp


def v2(n):
    n = abs(int(n))
    e = 0
    while n and n % 2 == 0:
        n //= 2
        e += 1
    return e


def c1(n, k):
    """Unsigned Stirling number of the first kind."""
    if n < k:
        return 0
    return int(sp.functions.combinatorial.numbers.stirling(n, k, kind=1,
                                                            signed=False))


def product_jet(n, j, divided_derivatives):
    # V^j/j! has r-th derivative c(r,j).
    return sum(comb(n, r) * divided_derivatives[r] * c1(n - r, j)
               for r in range(n + 1))


def matrix_from_layers(D, layers):
    N = 3 * D
    return sp.Matrix(N, N, lambda n, col:
                     product_jet(n, col % D, layers[col // D]))


def degenerate_layers(N):
    layers = []
    for i in range(3):
        a = [0] * N
        a[i] = 1
        layers.append(a)
    return layers


def exponential_matrix(D):
    # Columns e^{-kV} V^j/j!, in k-major order.
    N = 3 * D
    return sp.Matrix(N, N, lambda n, col:
                     comb(n, col % D) * (-(col // D)) ** (n - col % D)
                     if n >= col % D else 0)


def main():
    for D in range(1, 11):
        W = exponential_matrix(D)
        assert abs(int(W.det(method="domain-ge"))) == 2 ** (D * D)

        G = matrix_from_layers(D, degenerate_layers(3 * D))
        assert abs(int(G.det(method="domain-ge"))) == 2 ** (D * (D - 1))

    D = 5
    N = 3 * D
    one = [0] * N
    one[0] = 1
    u1 = [0] + [2 ** (r - 1) for r in range(1, N)]
    u2 = [0, 0, 1] + [2 ** (r - 2) for r in range(3, N)]
    bad = int(matrix_from_layers(D, [one, u1, u2]).det(method="domain-ge"))
    assert bad == 432602654351005581312
    assert v2(bad) == 19 < D * (D - 1)

    # Exact derivatives at zero of ((exp(2g)-1)/2)^2/2.
    for r in range(2, 80):
        wanted = 2 ** (r - 2) * (2 ** (r - 1) - 1)
        direct = sum(comb(r, a) * 2 ** (a - 1) * 2 ** (r - a - 1)
                     for a in range(1, r)) // 2
        assert direct == wanted

    print("PASS: Note 1863 degeneration and filtered counterexample")


if __name__ == "__main__":
    main()
