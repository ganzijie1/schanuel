#!/usr/bin/env python3
"""Exact checks for the unique boundary leak of a truncated divided jet."""

import sympy as sp


t = sp.symbols("t")

for degree in range(1, 10):
    coefficients = sp.symbols(f"a0:{degree + 1}")
    g = sum(coefficients[q] * t**q for q in range(degree + 1))
    for K in range(degree + 1):
        jets = sp.Matrix([sp.diff(g, t, q) / sp.factorial(q)
                          for q in range(K + 1)])
        N = sp.zeros(K + 1)
        for q in range(K):
            N[q, q + 1] = q + 1
        omitted = (K + 1) * sp.diff(g, t, K + 1) / sp.factorial(K + 1)
        boundary = sp.zeros(K + 1, 1)
        boundary[K] = omitted
        assert sp.simplify(sp.diff(jets, t) - N * jets - boundary) == sp.zeros(K + 1, 1)
        if K == degree:
            assert omitted == 0

# Below the degree wall the leak is genuinely nonzero for a generic polynomial.
g = 3 + 2*t + 5*t**2 + 7*t**3
K = 1
leak = (K + 1) * sp.diff(g, t, K + 1) / sp.factorial(K + 1)
assert sp.expand(leak) == 10 + 42*t

print("PASS note2181: every truncated divided-jet chain has one and only one final-row boundary leak")

