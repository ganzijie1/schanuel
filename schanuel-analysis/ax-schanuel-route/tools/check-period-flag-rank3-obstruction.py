#!/usr/bin/env python3
"""Exact low-rank obstruction to a literal Katz--Pade period flag."""

from __future__ import annotations

from itertools import permutations

import sympy as sp


x = sp.symbols("x")


def translation(size: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                x ** (column - row) / sp.factorial(column - row)
                if column >= row
                else 0
                for column in range(size)
            ]
            for row in range(size)
        ]
    )


def exponential_minus(size: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                (-1) ** (row - column) * sp.binomial(row, column)
                if row >= column
                else 0
                for column in range(size)
            ]
            for row in range(size)
        ]
    )


def quotient_pade(rank: int) -> sp.Matrix:
    size = 2 * rank
    shift = translation(size)
    comparison = shift * exponential_minus(size)
    return sp.simplify((shift * comparison.inv())[:rank, rank:])


# Rank three: Griffiths transversality for a full flag would force the first
# flag line derivative to lie in the first flag plane.
p3 = quotient_pade(3)
columns = [p3[:, index] for index in range(3)]
primary = sp.factor(sp.Matrix.hstack(columns[0], columns[1], columns[0].diff(x)).det())
expected = x**15 * (x**3 - 18 * x**2 + 90 * x - 120) / sp.Integer(7464960)
assert sp.factor(primary - expected) == 0

obstructions = {}
for ordering in permutations(range(3)):
    first, second, _ = ordering
    obstruction = sp.factor(
        sp.Matrix.hstack(
            columns[first], columns[second], columns[first].diff(x)
        ).det()
    )
    assert obstruction != 0
    obstructions[ordering] = obstruction

# Every obstruction is nonzero near the positive cusp: divide by its exact
# x-adic order and check that the residual constant is nonzero.
for obstruction in obstructions.values():
    polynomial = sp.Poly(sp.expand(obstruction), x)
    lowest_degree = min(monomial[0] for monomial, _ in polynomial.terms())
    assert sp.expand(obstruction / x**lowest_degree).subs(x, 0) != 0


# Rank two: the literal selected line is real, so its weight-one symplectic
# Hodge norm vanishes instead of being positive.
p2 = quotient_pade(2)
v = p2[:, 0]
expected_v = sp.Matrix(
    [x**4 * (x - 3) / 12, x**3 * (x - 4) / 4]
)
assert sp.simplify(v - expected_v) == sp.zeros(2, 1)
j = sp.Matrix([[0, 1], [-1, 0]])
assert sp.simplify((v.T * j * v)[0]) == 0


print("literal Katz--Pade period-flag low-rank obstruction: passed")
