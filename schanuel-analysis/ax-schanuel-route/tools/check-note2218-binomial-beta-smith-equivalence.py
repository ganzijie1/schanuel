#!/usr/bin/env python3
"""Checks for Note 2218's binomial/beta Smith equivalence."""

from itertools import combinations
from math import lcm

import sympy as sp


S = sp.symbols("S")


def lcm_upto(n):
    value = 1
    for j in range(1, n + 1):
        value = lcm(value, j)
    return value


def beta_moments(count):
    values = [sp.Integer(0)] * count
    values[0] = S
    if count > 1:
        values[1] = 3*S - 2
    for n in range(1, count - 1):
        values[n + 1] = sp.cancel(
            (3*(2*n + 1)*values[n] - n*values[n - 1]) / sp.Integer(n + 1)
        )
    return values


# Exhaustive symbolic minors grow quickly; m <= 4 already checks both
# nontrivial redundancies and the full double-width pattern.
for m in range(1, 5):
    K = 2*m
    binomial = sp.Matrix(m, K, lambda i, j:
                         sp.binomial(j, i)*S**(j-i) if i <= j else 0)
    assert sp.expand(binomial[:, :m].det()) == 1

    for j in range(K):
        for i in range(m - 1):
            assert sp.diff(binomial[i, j], S) == (i + 1)*binomial[i + 1, j]

    n0 = 1
    moments = beta_moments(n0 + m + K)
    beta = sp.Matrix(m, K, lambda i, j:
                     lcm_upto(n0 + m - 1 + j)*moments[n0 + i + j])
    maximal = [sp.Poly(sp.expand(beta[:, cols].det()), S)
               for cols in combinations(range(K), m)]
    common = maximal[0]
    for minor in maximal[1:]:
        common = sp.gcd(common, minor)
    assert common.degree() == 0

print("note2218 binomial jet and beta Hankel packets have unit Smith class")
