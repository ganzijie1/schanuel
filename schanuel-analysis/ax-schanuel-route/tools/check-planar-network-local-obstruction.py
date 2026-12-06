#!/usr/bin/env python3
"""Audit the smallest planar-network sign obstruction in the central minor.

The obstruction is already contained in the odd channel with amplitude m=1,
where O_1=1.  Thus it is independent of the nontrivial PF convolutions.
This checker proves only a no-go statement for realizing the *whole* central
matrix as an ordinary nonnegative planar path matrix.  It does not rule out a
determinant-specific LGV identity after additional basis changes.
"""

from __future__ import annotations

import importlib.util
import itertools
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


STAIR = load("check-explicit-total-degree-central-staircase.py", "network_stair")
PARITY = load("check-parity-laurent-birkhoff.py", "network_parity")


ROWS = ((0, -1), (1, -2), (1, 0))
COLUMNS = ((0, 1, 0, 0), (0, 1, 0, 2), (0, 1, 1, 1))
EXPECTED = ((1, 1, 1), (0, 2, 1), (0, 0, 1))


def obstruction_matrix():
    return tuple(
        tuple(PARITY.literal_entry(q, n, i, j, u, v)
              for i, j, u, v in COLUMNS)
        for q, n in ROWS
    )


def two_by_two_minors(matrix, row_order, column_order):
    result = []
    for a, b in itertools.combinations(range(3), 2):
        r, s = row_order[a], row_order[b]
        for c, d in itertools.combinations(range(3), 2):
            u, v = column_order[c], column_order[d]
            result.append(matrix[r][u] * matrix[s][v]
                          - matrix[r][v] * matrix[s][u])
    return result


def audit_orders(matrix):
    audit = []
    for row_order in itertools.permutations(range(3)):
        best_negative = 10
        best_column_order = None
        best_minors = None
        for column_order in itertools.permutations(range(3)):
            minors = two_by_two_minors(matrix, row_order, column_order)
            negative = sum(value < 0 for value in minors)
            if negative < best_negative:
                best_negative = negative
                best_column_order = column_order
                best_minors = minors
        audit.append((row_order, best_negative, best_column_order,
                      tuple(sorted(best_minors))))
    return audit


def audit_membership(max_degree=100):
    memberships = []
    for L in range(1, max_degree + 1):
        B, _Q, G, _surplus = STAIR.ledger(L)
        for q, n in ROWS:
            left, right = STAIR.BASE.central_bounds(L, q)
            assert left <= n <= right
        # Every predecessor of one of our columns has total degree at most
        # three, so its coordinates are at most three.  Count its exact
        # position without ever constructing the enormous full basis.
        bounded_low_columns = [
            (i, j, u, v)
            for i in range(min(L, 3) + 1)
            for j in range(min(L, 3) + 1)
            for u in range(min(B - 1, 3) + 1)
            for v in range(min(B - 1, 3) + 1)
            if i + j + u + v <= 3
        ]
        bounded_low_columns.sort(key=lambda z: (sum(z),) + z)
        for column in COLUMNS:
            assert bounded_low_columns.index(column) < G
        memberships.append((L, G))
    return memberships


if __name__ == "__main__":
    matrix = obstruction_matrix()
    assert matrix == EXPECTED

    # q+n is odd for every selected row; i+j=1 for every selected column.
    # Hence this block uses only O_1(w)=1 and no diagonal correction at all.
    assert all((q + n) % 2 for q, n in ROWS)
    assert all(i + j == 1 for i, j, _u, _v in COLUMNS)
    assert PARITY.symbol(1, 1) == [1]

    order_audit = audit_orders(matrix)
    assert len(order_audit) == 6
    assert all(best_negative >= 1
               for _rows, best_negative, _columns, _minors in order_audit)
    # The bound is sharp: every row order admits a column order with exactly
    # one negative 2x2 minor, but none admits zero.
    assert all(best_negative == 1
               for _rows, best_negative, _columns, _minors in order_audit)

    memberships = audit_membership()
    print({
        "local_matrix": matrix,
        "row_column_orders_checked": 36,
        "minimum_negative_2x2_minors": 1,
        "channel": "odd, O_1=1",
        "staircase_membership_checked": (memberships[0][0], memberships[-1][0]),
    })
    print("PASS: no row/column ordering makes the universal local block TN2")
