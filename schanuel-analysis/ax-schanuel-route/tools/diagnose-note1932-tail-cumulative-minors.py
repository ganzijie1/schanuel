#!/usr/bin/env python3
"""Exact N=1 minor scan for the Abel tail-cumulative matrix."""

import itertools
import math
from fractions import Fraction


def determinant(matrix):
    n = len(matrix)
    if n == 0:
        return 1
    work = [list(row) for row in matrix]
    sign = 1
    previous = 1
    for k in range(n - 1):
        if work[k][k] == 0:
            pivot = next((i for i in range(k + 1, n) if work[i][k]), None)
            if pivot is None:
                return 0
            work[k], work[pivot] = work[pivot], work[k]
            sign = -sign
        pivot = work[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                work[i][j] = (work[i][j] * pivot - work[i][k] * work[k][j]) // previous
        previous = pivot
    return sign * work[-1][-1]


def audit(n_scale=1):
    g, length, s = 4 * n_scale, 59 * n_scale, 7 * n_scale
    common = 1
    for denominator in range(length + 1, 2 * length + 1):
        common = math.lcm(common, denominator)

    rows = [[0] * g for _ in range(length + 1)]
    tails = [Fraction(0)] * g
    for a in range(length, 0, -1):
        sign = (-1) ** (length - a)
        tails[0] += Fraction(sign * math.factorial(a + s), a + length)
        for j in range(1, g):
            tails[j] += sign * math.factorial(a + s + j - 1)
        rows[a][0] = tails[0].numerator * (common // tails[0].denominator)
        for j in range(1, g):
            rows[a][j] = int(tails[j]) * common

    reports = []
    for order in range(1, g + 1):
        counts = {-1: 0, 0: 0, 1: 0}
        witnesses = {}
        parity_signatures = {}
        for columns in itertools.combinations(range(g), order):
            parity_signatures[columns] = set()
            for indices in itertools.combinations(range(1, length + 1), order):
                value = determinant([[rows[a][j] for j in columns] for a in indices])
                signature = (value > 0) - (value < 0)
                counts[signature] += 1
                witnesses.setdefault(signature, (indices, columns, value))
                parity_signatures[columns].add(signature * (-1) ** sum(indices))
        reports.append((order, counts, witnesses, parity_signatures))
    for order, counts, witnesses, parity_signatures in reports:
        print({
            "order": order,
            "counts": counts,
            "negative_witness": witnesses.get(-1),
            "zero_witness": witnesses.get(0),
            "positive_witness": witnesses.get(1),
            "sign_times_row_parity_by_columns": parity_signatures,
        })


if __name__ == "__main__":
    audit()
