#!/usr/bin/env python3
"""Exact audit for Note 1972's stability no-go and translated compounds."""

from itertools import combinations
from math import comb

import sympy as sp


def euler_hankel(coefficients, order):
    moments = [sum(coefficients[k] * k ** j for k in range(len(coefficients)))
               for j in range(2 * order - 1)]
    return sp.Matrix(order, order, lambda i, j: moments[i + j]).det(
        method="domain-ge")


def check_stability_multiplier_counterexample():
    z = sp.symbols("z")
    roots = [304, 30, 42, 217]
    source = sp.Poly(sp.prod(z - root for root in roots), z)
    falling = 1
    output = sp.Integer(0)
    for k in range(5):
        if k:
            falling *= 100 - k + 1
        gamma = falling * sp.Rational(101 - k, 101)
        output += source.nth(k) * gamma * z ** k
    output = sp.Poly(output, z)
    assert output.count_roots(0, sp.oo) == 4
    assert sp.discriminant(output.as_expr(), z) != 0
    coefficients = [output.nth(k) for k in range(5)]
    assert euler_hankel(coefficients, 2) == -sp.Rational(
        393550437085534512000, 10201)
    assert euler_hankel(coefficients, 4) == -sp.Rational(
        1334730488012437198977529348932403200000000, 104060401)


def convolution(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def translated_coefficients(n, d):
    # U[k] is the coefficient vector of (n+u)^fall_k.
    U = [[1]]
    for k in range(1, n + 1):
        U.append(convolution(U[-1], [n - k + 1, 1]))

    answer = {}
    for subset in combinations(range(n + 1), d):
        up = [1]
        vp = [1]
        scale = (-1) ** (sum(subset) + d // 2)
        for k in subset:
            up = convolution(up, U[k])
            vp = convolution(vp, [n - k, 1])
            scale *= comb(n, k) ** 2
        for i in range(d):
            for j in range(i + 1, d):
                scale *= (subset[j] - subset[i]) ** 2
        for i, x in enumerate(up):
            for j, y in enumerate(vp):
                answer[i, j] = answer.get((i, j), 0) + scale * x * y
    return answer


def check_translated_compound_evidence():
    ranges = {4: 15, 6: 13, 8: 11, 10: 11}
    for d, maximum in ranges.items():
        for n in range(d, maximum + 1):
            coefficients = translated_coefficients(n, d)
            nonzero = [value for value in coefficients.values() if value]
            assert nonzero and min(nonzero) > 0

    second = translated_coefficients(4, 2)
    assert any(value < 0 for value in second.values())

    # The raw coefficient cone itself eventually fails at d=4, n=21.
    twenty_one = translated_coefficients(21, 4)
    negatives = sorted((key, value) for key, value in twenty_one.items()
                       if value < 0)
    assert negatives == [
        ((71, 1), -821565965071443452942390400000),
        ((72, 1), -23850877995559037016236160000),
    ]


if __name__ == "__main__":
    check_stability_multiplier_counterexample()
    check_translated_compound_evidence()
    print("Note 1972 stability/compound audit: PASS")
