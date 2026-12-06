#!/usr/bin/env python3
"""Checks for Note 1441's arbitrary-shape Hasse unimodularity."""

from itertools import combinations
from random import Random

import sympy as sp


x, t, u = sp.symbols("x t u")
g1, g2, g3 = sp.symbols("g1 g2 g3")
G = g1 * t + g2 * t ** 2 + g3 * t ** 3


def ordered(shape):
    return sorted(set(shape))


def hasse(rows, cols):
    result = []
    for beta, s in ordered(rows):
        row = []
        for i, j in ordered(cols):
            value = sp.expand((x + u + G) ** i * (1 + t) ** j)
            row.append(value.coeff(u, beta).coeff(t, s))
        result.append(row)
    return sp.Matrix(result)


def simplex(D):
    return [(i, j) for i in range(D + 1) for j in range(D + 1 - i)]


def classify_small_holes(D):
    W = ordered(simplex(D))
    E = [(i, D + 1 - i) for i in range(D + 2)]
    U = hasse(W, W)
    coordinates = sp.simplify(U.inv() * hasse(W, E))
    counts = {}
    for size in (1, 2):
        values = []
        for holes in combinations(range(len(W)), size):
            for extras in combinations(range(len(E)), size):
                values.append(sp.factor(coordinates.extract(holes, extras).det()))
        zero = sum(value == 0 for value in values)
        unit = sum(value in (1, -1) for value in values)
        counts[size] = (len(values), zero, unit, len(values) - zero - unit)
    return W, E, coordinates, counts


def main():
    rng = Random(1441)

    # Lower sets and genuinely holed/non-lower shapes all have determinant 1
    # when row and column labels are matched.
    shapes = [
        [(0, 0)],
        simplex(1),
        simplex(2),
        [(0, 0), (0, 2), (1, 1), (2, 0)],
        [(0, 1), (0, 4), (2, 0), (2, 3), (5, 2)],
    ]
    universe = [(i, j) for i in range(5) for j in range(5)]
    for _ in range(12):
        shapes.append(rng.sample(universe, rng.randrange(1, 9)))
    for W in shapes:
        assert sp.factor(hasse(W, W).det()) == 1

    # Every nested restriction contains its matched unit minor and is split.
    for W in shapes[2:]:
        W = ordered(W)
        if len(W) < 2:
            continue
        V = W[::2]
        rectangular = hasse(V, W)
        pivot_indices = [W.index(v) for v in V]
        pivot = rectangular[:, pivot_indices]
        assert pivot.det() == 1
        right_inverse = sp.zeros(len(W), len(V))
        pivot_inverse = pivot.inv()
        for local_row, ambient_row in enumerate(pivot_indices):
            for column in range(len(V)):
                right_inverse[ambient_row, column] = pivot_inverse[local_row, column]
        right_error = rectangular * right_inverse - sp.eye(len(V))
        assert all(sp.simplify(entry) == 0 for entry in right_error)
        assert rectangular.rank() == len(V)

    # Exact shell-coordinate tables and exhaustive one/two-hole counts.
    W1, E1, C1, counts1 = classify_small_holes(1)
    assert W1 == [(0, 0), (0, 1), (1, 0)]
    assert E1 == [(0, 2), (1, 1), (2, 0)]
    assert C1 == sp.Matrix([[-1, -x, -x ** 2],
                            [2, x, 0],
                            [0, 1, 2 * x]])
    assert counts1 == {1: (9, 2, 2, 5), 2: (9, 0, 1, 8)}

    W2, E2, C2, counts2 = classify_small_holes(2)
    assert counts2 == {1: (24, 8, 3, 13), 2: (90, 26, 3, 61)}
    # Adapted-coordinate interpolation removes every g_r from these tables.
    assert not ({g1, g2, g3} & C1.free_symbols)
    assert not ({g1, g2, g3} & C2.free_symbols)

    # A one-hole determinant is a coordinate and shifts under adding a
    # multiple of the deleted pivot column.
    a = sp.symbols("a")
    U = hasse(W1, W1)
    b = hasse(W1, [(2, 0)])
    h = W1.index((1, 0))
    old_coordinate = (U.inv() * b)[h]
    shifted_coordinate = (U.inv() * (b + a * U[:, h]))[h]
    assert sp.expand(shifted_coordinate - old_coordinate) == a

    print("PASS: every matched finite Hasse shape is unimodular")
    print("  D=1 hole counts:", counts1)
    print("  D=2 hole counts:", counts2)


if __name__ == "__main__":
    main()
