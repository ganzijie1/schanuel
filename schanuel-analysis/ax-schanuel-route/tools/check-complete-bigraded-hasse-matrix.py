#!/usr/bin/env python3
"""Exact checks for Note 1437's complete bigraded Hasse frame."""

from itertools import product
from math import comb

import sympy as sp


def index_sets(D):
    columns = [(i, j) for i in range(D + 1) for j in range(D - i + 1)]
    rows = [(beta, s) for beta in range(D + 1)
            for s in range(D - beta + 1)]
    return rows, columns


def hasse_matrix(D):
    t, u, x = sp.symbols("t u x")
    coefficients = sp.symbols("g1:" + str(D + 1))
    G = sum(coefficients[r - 1] * t**r for r in range(1, D + 1))
    rows, columns = index_sets(D)
    matrix = []
    for beta, s in rows:
        line = []
        for i, j in columns:
            polynomial = sp.expand((x + u + G) ** i * (1 + t) ** j)
            line.append(polynomial.coeff(u, beta).coeff(t, s))
        matrix.append(line)
    return sp.Matrix(matrix), rows, columns


for D in range(0, 5):
    matrix, rows, columns = hasse_matrix(D)
    assert matrix.rows == matrix.cols == comb(D + 2, 2)

    # Block zero below the beta/i diagonal and exact Pascal diagonal blocks.
    for r, (beta, s) in enumerate(rows):
        for c, (i, j) in enumerate(columns):
            if beta > i:
                assert matrix[r, c] == 0
            if beta == i:
                assert matrix[r, c] == comb(j, s)
    assert sp.factor(matrix.det()) == 1

    E = comb(D + 2, 3)
    assert sum(s for beta, s in rows) == E
    assert sum(beta for beta, s in rows) == E
    assert sum(i for i, j in columns) == E
    assert sum(j for i, j in columns) == E

    lam, b = sp.symbols("lambda b")
    simultaneous = matrix.copy()
    leaf_only = matrix.copy()
    for c, (i, j) in enumerate(columns):
        simultaneous[:, c] *= lam**i * b**j
        leaf_only[:, c] *= b**j
    assert sp.factor(simultaneous.det()) == lam**E * b**E
    assert sp.factor(leaf_only.det()) == b**E


def terminal_cost(D, T, assignment):
    rows, _ = index_sets(D)
    counts = {}
    tail = 0
    for (beta, _), terminal in zip(rows, assignment):
        assert terminal >= beta
        tail += terminal - beta
        counts[terminal] = counts.get(terminal, 0) + 1
    return T * tail + sum(n * (n - 1) // 2 for n in counts.values())


# Exhaust a finite window of the relaxed problem for small D.  The removal
# inequality in the note, not this bounded enumeration, proves the global
# statement for arbitrarily large terminal indices.
for D in range(0, 4):
    T = D + 1
    rows, _ = index_sets(D)
    choices = [range(beta, D + 2) for beta, _ in rows]
    costs = []
    minimizers = []
    for assignment in product(*choices):
        value = terminal_cost(D, T, assignment)
        costs.append(value)
        if value == comb(D + 2, 3):
            minimizers.append(assignment)
    base = tuple(beta for beta, s in rows)
    assert min(costs) == comb(D + 2, 3)
    assert minimizers == [base]

# Check the general removal bound used in the proof for a larger range.
for D in range(1, 100):
    T = D + 1
    base_collision = sum(comb(D - beta + 1, 2) for beta in range(D + 1))
    rows, _ = index_sets(D)
    extraction_order = sum(s for beta, s in rows)
    assert base_collision == comb(D + 2, 3)
    assert extraction_order == base_collision
    assert base_collision - extraction_order == 0
    assert T > D

print(
    {
        "determinant": 1,
        "scaled_character": "lambda^binom(D+2,3) b^binom(D+2,3)",
        "leaf_only_character": "b^binom(D+2,3)",
        "total_t_order": "binom(D+2,3)",
        "terminal_minimum": "binom(D+2,3), uniquely at a=beta",
        "net_clean_cauchy_gain": 0,
        "next_target": "overcomplete Hermite-Pade kernel with common extra order H",
    }
)
print("PASS")
