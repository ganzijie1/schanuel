#!/usr/bin/env python3
"""Exact audit of the Abel identity and its TP/MTP2 obstructions."""

from fractions import Fraction
from math import comb, factorial

import sympy as sp


def audit():
    n_scale = 1
    h, g, length, s = 2, 4, 59, 7
    r, x = sp.symbols("r x")

    def rising(value, count):
        return sp.prod(value + q for q in range(count))

    rows = [sp.expand(sum(comb(h, ell) * rising(x, k + ell)
                          for ell in range(h + 1))) for k in range(g)]
    basis = [sp.Integer(1)] + [
        sp.expand((r + length) * rising(r + s + 1, j - 1))
        for j in range(1, g)
    ]
    mu = [sp.Integer(0)] + [
        sp.Rational((-1) ** (length - q) * factorial(q + s), q + length)
        for q in range(1, length + 1)
    ]
    nu = [[sum(mu[q] * basis[j].subs(r, q)
               for q in range(a, length + 1)) for j in range(g)]
          for a in range(1, length + 1)]

    # Simplification (1.3).
    for a in (1, 2, 17, length):
        for j in range(1, g):
            expected = sum((-1) ** (length - q) * factorial(q + s + j - 1)
                           for q in range(a, length + 1))
            assert nu[a - 1][j] == expected

    # Abel identity for every row and column at N=1.
    for k in range(g):
        for j in range(g):
            direct = sum(mu[q] * rows[k].subs(x, q + length)
                         * basis[j].subs(r, q) for q in range(1, length + 1))
            abel = nu[0][j] * rows[k].subs(x, length + 1)
            abel += sum(
                nu[a - 1][j] * (rows[k].subs(x, a + length)
                                  - rows[k].subs(x, a + length - 1))
                for a in range(2, length + 1)
            )
            assert direct == abel

    positive_minor = sp.Matrix([[nu[a - 1][j] for j in (0, 1)]
                                for a in (1, 2)]).det()
    negative_minor = sp.Matrix([[nu[a - 1][j] for j in (0, 1)]
                                for a in (1, 3)]).det()
    assert positive_minor > 0 and negative_minor < 0

    z = sp.symbols("z", positive=True)
    log_second = sp.simplify(sp.diff(sp.log(sp.exp(2 * z) - sp.exp(z)), z, 2))
    assert sp.simplify(log_second + sp.exp(z) / (sp.exp(z) - 1) ** 2) == 0


if __name__ == "__main__":
    audit()
    print("Note 1932 Abel-factorization boundary: PASS")
