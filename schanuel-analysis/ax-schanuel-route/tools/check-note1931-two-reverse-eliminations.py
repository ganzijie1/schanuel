#!/usr/bin/env python3
"""Exact inequalities and representative two-level audit for Note 1931."""

from fractions import Fraction
from math import comb, factorial

import sympy as sp


def rising(x, count):
    return sp.prod(x + j for j in range(count))


def amplitude(n_scale, nodes):
    h, g, length, s = 2 * n_scale, 4 * n_scale, 59 * n_scale, 7 * n_scale

    def row_value(k, r):
        x = r + length
        return sum(comb(h, ell) * rising(x, k + ell)
                   for ell in range(h + 1))

    row_det = sp.Matrix([[row_value(k, node) for node in nodes]
                         for k in range(g)]).det()
    vandermonde = sp.prod(nodes[j] - nodes[i]
                          for i in range(g) for j in range(i + 1, g))
    weights = sp.prod(sp.Rational(factorial(node + s), node + length)
                      for node in nodes)
    return row_det * vandermonde * weights


def audit():
    # Uniform rational margin used in (3.2).
    assert Fraction(5, 2) * Fraction(10, 11) ** 2 > 1
    for n_scale in (1, 2, 3):
        g, length, s = 4 * n_scale, 59 * n_scale, 7 * n_scale
        assert Fraction(11 * n_scale - 1, 4) >= Fraction(5, 2)
        for r in (g, g + 1, length - 1):
            weight_ratio = Fraction((r + s + 1) * (r + length),
                                    r + length + 1)
            assert weight_ratio > r + s

    # Exact representative two-level tail transformation at N=1.
    n_scale, g, length = 1, 4, 59
    fixed = (1, 2)
    first_tail = {}
    for b in range(fixed[-1] + 1, length):
        first_tail[b] = sum(
            (-1) ** (length - t) * amplitude(n_scale, fixed + (b, t))
            for t in range(b + 1, length + 1)
        )
        assert first_tail[b] > 0
    assert all(first_tail[b + 1] > first_tail[b]
               for b in range(fixed[-1] + 1, length - 1))
    second_tail = sum((-1) ** ((length - 1) - b) * first_tail[b]
                      for b in range(fixed[-1] + 1, length))
    assert second_tail > 0


if __name__ == "__main__":
    audit()
    print("Note 1931 two reverse eliminations: PASS")
