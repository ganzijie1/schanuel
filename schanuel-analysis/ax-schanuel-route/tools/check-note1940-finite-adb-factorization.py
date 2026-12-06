#!/usr/bin/env python3
"""Exact audit of the finite A D B factorization in Note 1940."""

from fractions import Fraction
from math import comb, factorial


def audit(n_scale=1):
    L, s, q = 59 * n_scale, 7 * n_scale, 52 * n_scale
    g, h = 4 * n_scale, 2 * n_scale

    def rising(a, m):
        out = 1
        for i in range(m):
            out *= a + i
        return out

    def row_packet(r, k):
        return sum(comb(h, ell) * rising(r + L, k + ell)
                   for ell in range(h + 1))

    a = [[
        sum(comb(h, ell) * factorial(L + k + n + ell)
            for ell in range(h + 1))
        for n in range(L)
    ] for k in range(g)]

    b = []
    for n in range(L):
        row = [Fraction(factorial(n + s + 1), factorial(n + L + 1))]
        row.extend(
            Fraction(factorial(n + s + j), factorial(n + L))
            for j in range(1, g)
        )
        b.append(row)

    product = [[
        sum(Fraction(a[k][n]) * (-1) ** (L - 1 - n) * b[n][j]
            for n in range(L))
        for j in range(g)
    ] for k in range(g)]

    direct = []
    for k in range(g):
        row = []
        for j in range(g):
            if j == 0:
                value = sum(
                    Fraction((-1) ** (L - r) * factorial(r + s), r + L)
                    * row_packet(r, k)
                    for r in range(1, L + 1)
                )
            else:
                value = sum(
                    (-1) ** (L - r) * factorial(r + s + j - 1)
                    * row_packet(r, k)
                    for r in range(1, L + 1)
                )
            row.append(value)
        direct.append(row)

    assert product == direct


if __name__ == "__main__":
    audit()
    print("Note 1940 finite ADB factorization: PASS")
