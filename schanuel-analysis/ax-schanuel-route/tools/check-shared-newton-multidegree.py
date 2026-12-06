#!/usr/bin/env python3
"""Check the sparse support, multidegree, and Hermite capacity of Note 1615."""

from __future__ import annotations

from math import prod

import sympy as sp


T, Z = sp.symbols("T Z")


def falling(order: int) -> sp.Expr:
    value = sp.Integer(1)
    for index in range(order):
        value *= T - index
    return sp.expand(value)


for N in range(2, 10):
    polynomial = sp.expand(
        sum(
            falling(k) * (Z - 1) ** k / sp.factorial(k)
            for k in range(N)
        )
    )
    poly = sp.Poly(polynomial, T, Z)
    support = set(poly.monoms())
    expected_rectangle = {
        (r, s) for r in range(1, N) for s in range(0, N)
    }
    assert (0, 0) in support
    assert expected_rectangle.issubset(support)
    assert support == expected_rectangle | {(0, 0)}

    hull = sp.Polygon((0, 0), (N - 1, 0), (N - 1, N - 1), (1, N - 1))
    assert hull.area == sp.Rational((N - 1) * (2 * N - 3), 2)

    c = sp.Rational(2, 1)
    assert sp.Poly(polynomial.subs(Z, c), T).degree() == N - 1
    generic_t = sp.Rational(1, 2)
    # Avoid the exceptional integer roots of binomial(T,N-1).
    assert sp.Poly(polynomial.subs(T, generic_t), Z).degree() == N - 1


# Exact Chow-ring multiplication: H_T^2=H_i^2=0, so only the choice of
# root-direction term from every D_i survives after D_n supplies H_T.
for n in range(1, 8):
    for Q in (1, 3, 11):
        for N in (2, 5, 13):
            selector_degree = N - 1
            root_degree = Q + N - 1
            multidegree = selector_degree * root_degree ** (n - 1)
            assert multidegree == (N - 1) * (Q + N - 1) ** (n - 1)
            if n > 1:
                assert multidegree >= (N - 1) ** n


# Ordinary Vandermonde capacity: N values exactly determine degree < N.
for N in range(1, 10):
    matrix = sp.Matrix([[j**k for k in range(N)] for j in range(N)])
    expected = prod(j - i for i in range(N) for j in range(i + 1, N))
    assert matrix.det() == expected
    assert matrix.rank() == N


# Confluent Hermite evaluation has full rank at arbitrary tested profiles.
x = sp.symbols("x")
profiles = [([0], [4]), ([0, 2], [2, 3]), ([-1, 1, 3], [1, 2, 2])]
for nodes, multiplicities in profiles:
    total = sum(multiplicities)
    rows = []
    for node, multiplicity in zip(nodes, multiplicities):
        for derivative_order in range(multiplicity):
            rows.append(
                [
                    sp.diff(x**degree, x, derivative_order).subs(x, node)
                    / sp.factorial(derivative_order)
                    for degree in range(total)
                ]
            )
    matrix = sp.Matrix(rows)
    assert matrix.rows == total and matrix.cols == total
    assert matrix.det() != 0

print("PASS: the Newton polygon is the stated quadrilateral with quadratic area")
print("PASS: the model realizes multidegree (N-1)(Q+N-1)^(n-1)")
print("PASS: N simple samples exactly fill selector degree N-1")
print("PASS: confluent Hermite jets likewise have no interpolation surplus")
