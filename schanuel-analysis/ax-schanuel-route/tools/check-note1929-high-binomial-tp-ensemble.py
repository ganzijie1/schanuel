#!/usr/bin/env python3
"""Exact audit of the identities and finite instances in Note 1929."""

from math import comb, factorial
from itertools import combinations

import sympy as sp


def audit():
    x = sp.symbols("x")
    for n_scale in (1, 2):
        h, g, length = 2 * n_scale, 4 * n_scale, 59 * n_scale
        phi = lambda v: sp.expand(sum(
            comb(h, ell) * sp.rf(v + 1, ell) for ell in range(h + 1)
        ))
        unified = [sp.expand(sum(
            comb(h, ell) * sp.rf(x, k + ell) for ell in range(h + 1)
        )) for k in range(g)]
        assert sp.expand(unified[0] - phi(x - 1)) == 0
        for d in range(g - 1):
            ordinary = sp.expand(x * sp.rf(x + 1, d) * phi(x + d))
            assert sp.expand(unified[d + 1] - ordinary) == 0

        # Exact representative ordered minors.  Consecutive and spread-out
        # nodes exercise the claimed orientation without making this checker
        # an attempted proof of total positivity.
        node_sets = [
            tuple(range(1, g + 1)),
            tuple(range(length - g + 1, length + 1)),
            tuple(1 + j * ((length - 1) // (g - 1)) for j in range(g)),
        ]
        for nodes in node_sets:
            matrix = sp.Matrix([[poly.subs(x, node + length) for node in nodes]
                                for poly in unified])
            assert matrix.det() > 0

        # The positive node weight grows strictly; this is the quantitative
        # input reserved for the remaining alternating-sum lemma.
        for r in range(1, length):
            left = factorial(r + 1 + 7 * n_scale) * (r + length)
            right = factorial(r + 7 * n_scale) * (r + length + 1)
            assert left > right


if __name__ == "__main__":
    audit()
    print("Note 1929 high binomial-TP ensemble: PASS")
