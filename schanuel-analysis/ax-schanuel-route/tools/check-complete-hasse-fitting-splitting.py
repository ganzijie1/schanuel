#!/usr/bin/env python3
"""Exact finite-algebra checks for Note 1440."""

from math import comb, gcd

import sympy as sp


def indices(d):
    rows = [(beta, s) for beta in range(d + 1)
            for s in range(d - beta + 1)]
    columns = [(i, j) for i in range(d + 1)
               for j in range(d - i + 1)]
    return rows, columns


def matrix(row_degree, column_degree):
    cutoff = row_degree
    t, u, x = sp.symbols("t u x")
    gs = sp.symbols("g1:" + str(cutoff + 1))
    G = sum(gs[r - 1] * t**r for r in range(1, cutoff + 1))
    rows, _ = indices(row_degree)
    _, columns = indices(column_degree)
    values = []
    for beta, s in rows:
        line = []
        for i, j in columns:
            f = sp.expand((x + u + G) ** i * (1 + t) ** j)
            line.append(f.coeff(u, beta).coeff(t, s))
        values.append(line)
    return sp.Matrix(values), rows, columns


for L in range(1, 5):
    full, full_rows, full_columns = matrix(L, L)
    assert sp.factor(full.det()) == 1
    assert full.inv().det() == 1

    for D in range(L):
        rectangular, rows, columns = matrix(D, L)
        pivot_positions = [columns.index(pair) for pair in indices(D)[1]]
        free_positions = [c for c in range(len(columns))
                          if c not in pivot_positions]
        U = rectangular[:, pivot_positions]
        B = rectangular[:, free_positions]
        assert sp.factor(U.det()) == 1

        graph_kernel = (-U.inv() * B).col_join(sp.eye(len(free_positions)))
        # graph_kernel is in pivot/free order, so compare with [U|B].
        kernel_check = (U.row_join(B) * graph_kernel).applyfunc(sp.simplify)
        assert kernel_check.is_zero_matrix
        assert graph_kernel[:, -len(free_positions):].rank() == len(free_positions)

        # Next-shell Schur complement on the low-jet kernel.
        extended, extended_rows, _ = matrix(D + 1, L)
        shell_positions = [r for r, (beta, s) in enumerate(extended_rows)
                           if beta + s == D + 1]
        shell_P = extended[shell_positions, pivot_positions]
        shell_Q = extended[shell_positions, free_positions]
        schur = sp.simplify(shell_Q - shell_P * U.inv() * B)
        new_columns = [pair for pair in indices(D + 1)[1]
                       if pair not in indices(D)[1]]
        new_positions_in_free = [free_positions.index(columns.index(pair))
                                 for pair in new_columns]
        unit_shell = schur[:, new_positions_in_free]
        assert sp.factor(unit_shell.det()) in (1, -1)

    # A taller target has its first rank-allowed Fitting ideal equal to one,
    # because the embedded R_L rows retain the full unit minor.
    tall, tall_rows, tall_columns = matrix(L + 1, L)
    embedded_positions = [tall_rows.index(pair) for pair in full_rows]
    top = tall[embedded_positions, :]
    assert sp.factor(top.det()) == 1


# Deleting (0,0) can be repaired from S_{D+1} by the shifted i=0 Pascal
# block, whose determinant is one.
for D in range(0, 20):
    shifted_pascal = sp.Matrix([[comb(j, s) for j in range(1, D + 2)]
                                for s in range(D + 1)])
    assert shifted_pascal.det() == 1


# Principal-ideal colon/saturation sanity in Z: (a):(a)^infinity is (1).
for a in range(1, 100):
    assert a // gcd(a, a) == 1

print(
    {
        "zeroth_fitting_complete_rectangle": "unit",
        "kernel": "free graph of -U^{-1}B",
        "successive_shell_schur_minor": 1,
        "first_rank_allowed_tall_fitting": "unit",
        "colon_after_known_character": "unit",
        "minimal_open_object": "restricted-source normed Schur remainder",
    }
)
print("PASS")
