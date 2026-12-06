#!/usr/bin/env python3
"""Exact checks for Note 2134's Ferrers Hermite determinant."""

from __future__ import annotations

import itertools
import math

import sympy as sp


eps = sp.symbols("eps", nonzero=True)


def canonical(shape):
    return sorted(shape, key=lambda alpha: (sum(alpha), -alpha[0], alpha[1:]))


def is_downset(shape):
    shape = set(shape)
    for alpha in shape:
        for beta in itertools.product(*(range(value + 1) for value in alpha)):
            if beta not in shape:
                return False
    return True


def coefficient(index, symbols):
    if any(value < 0 for value in index):
        return 0
    if all(value == 0 for value in index):
        return 0
    if index[0] == 1 and all(value == 0 for value in index[1:]):
        return eps
    if index not in symbols:
        symbols[index] = sp.symbols("a_" + "_".join(map(str, index)))
    return symbols[index]


shapes = [
    {(0,)},
    {(0,), (1,), (2,), (3,)},
    {(0, 0), (1, 0), (0, 1)},
    {(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (0, 2)},
    {(0, 0), (1, 0), (2, 0), (0, 1)},
    {(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1),
     (1, 1, 0), (1, 0, 1)},
]

for shape in shapes:
    assert is_downset(shape)
    ordered = canonical(shape)
    dimension = len(ordered[0])
    e0 = (1,) + (0,) * (dimension - 1)
    symbols = {}
    matrix = sp.Matrix([
        [coefficient(tuple(alpha[j] + e0[j] - beta[j]
                           for j in range(dimension)), symbols)
         for beta in ordered]
        for alpha in ordered
    ])
    assert sp.factor(matrix.det() - eps ** len(ordered)) == 0

    ordinary_factor = math.prod(
        math.prod(math.factorial(alpha[j] + e0[j])
                  for j in range(dimension))
        for alpha in ordered
    )
    assert ordinary_factor > 0

# Sorting one side changes exactly by its permutation sign.
shape = shapes[3]
ordered = canonical(shape)
e0 = (1, 0)
symbols = {}
matrix = sp.Matrix([
    [coefficient((alpha[0] + 1 - beta[0], alpha[1] - beta[1]), symbols)
     for beta in ordered]
    for alpha in ordered
])
permutation = list(reversed(range(len(ordered))))
reordered_columns = matrix[:, permutation]
parity = (-1) ** (len(ordered) * (len(ordered) - 1) // 2)
assert sp.factor(reordered_columns.det() - parity * matrix.det()) == 0

print("PASS: Note 2134 arbitrary Ferrers nonvanishing and sorting sign")
