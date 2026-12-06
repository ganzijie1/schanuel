#!/usr/bin/env python3
"""Exact symbolic audit of the all-s base terminal-log triangle.

This is not another finite-page matrix computation.  It checks the universal
Stirling block

    M[k,v] = v! S(k,v) / k!

and the truncated-log right vector.  Deleting row k=1 and pivoting rows
k=2,...,s-1 leaves column v=s-1; reducing row k=1 gives
(-1)^s (s-1) on that column and zero on v=s.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import factorial


def stirling2(n: int, k: int) -> int:
    table = [[0]*(k+1) for _ in range(n+1)]
    table[0][0] = 1
    for i in range(1, n+1):
        for j in range(1, min(i, k)+1):
            table[i][j] = table[i-1][j-1] + j*table[i-1][j]
    return table[n][k]


def entry(k: int, v: int) -> Fraction:
    return Fraction(factorial(v)*stirling2(k, v), factorial(k))


def rref(rows: list[list[Fraction]]):
    rows = [row[:] for row in rows]
    pivot_columns = []
    cursor = 0
    for column in range(len(rows[0]) if rows else 0):
        pivot = next((i for i in range(cursor, len(rows))
                      if rows[i][column]), None)
        if pivot is None:
            continue
        rows[cursor], rows[pivot] = rows[pivot], rows[cursor]
        scale = rows[cursor][column]
        rows[cursor] = [value/scale for value in rows[cursor]]
        for i in range(len(rows)):
            if i == cursor or not rows[i][column]:
                continue
            scale = rows[i][column]
            rows[i] = [a-scale*b for a, b in zip(rows[i], rows[cursor])]
        pivot_columns.append(column)
        cursor += 1
        if cursor == len(rows):
            break
    return rows, pivot_columns


def audit(s: int):
    assert s >= 2
    # Rows k=1,...,s-1 and terminal columns v=1,...,s.
    matrix = [[entry(k, v) for v in range(1, s+1)]
              for k in range(1, s)]
    deleted, pivot_columns = rref(matrix[1:])
    assert pivot_columns == list(range(s-2))

    target = matrix[0][:]
    for row, pivot in zip(deleted, pivot_columns):
        scale = target[pivot]
        target = [a-scale*b for a, b in zip(target, row)]

    expected = [Fraction(0)]*s
    expected[s-2] = Fraction((-1)**s*(s-1))
    assert target == expected

    logarithm = [Fraction((-1)**(v+1), v) for v in range(1, s+1)]
    pairings = [sum(a*b for a, b in zip(row, logarithm))
                for row in matrix]
    assert pairings == [Fraction(1)]+[Fraction(0)]*(s-2)
    assert target[s-2]*logarithm[s-2] == 1
    # The unused v=s column is zero because k<s throughout this block.
    assert all(row[s-1] == 0 for row in matrix)
    return {
        "s": s,
        "shape": [s-1, s],
        "deleted_target_pivots_v": [j+1 for j in pivot_columns],
        "unique_surviving_v": s-1,
        "unused_zero_column_v": s,
        "target_factor": int(target[s-2]),
        "terminal_log_coefficient": str(logarithm[s-2]),
        "pairing": str(target[s-2]*logarithm[s-2]),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-s", type=int, default=24)
    args = parser.parse_args()
    reports = [audit(s) for s in range(2, args.max_s+1)]
    for report in reports:
        print(report)
    print("PASS over Q: universal terminal Stirling triangle and log pairing")
