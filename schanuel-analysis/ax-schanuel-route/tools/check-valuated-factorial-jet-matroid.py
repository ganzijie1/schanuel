#!/usr/bin/env python3
"""Exact valuated-matroid audit for Note 1834."""

from itertools import combinations
from math import comb, factorial

from flint import fmpz_mat


def product(a, b):
    return [
        sum(comb(n, k) * a[k] * b[n - k] for k in range(n + 1))
        for n in range(len(a))
    ]


def powers(base, count):
    answer = [[1] + [0] * (len(base) - 1)]
    for _ in range(count):
        answer.append(product(answer[-1], base))
    return answer


def determinant(columns, selected, rows):
    matrix = fmpz_mat(
        rows,
        rows,
        [columns[c][r] for r in range(rows) for c in selected],
    )
    return int(matrix.det())


def valuation(value, prime):
    if value == 0:
        return None
    value = abs(value)
    answer = 0
    while value % prime == 0:
        value //= prime
        answer += 1
    return answer


def minimum_minor_valuation(columns, rows, prime):
    best = None
    for selected in combinations(range(len(columns)), rows):
        current = valuation(determinant(columns, selected, rows), prime)
        if current is not None and (best is None or current < best):
            best = current
    assert best is not None
    return best


def main():
    d, nmax = 2, 9
    u = [0] + [2**n for n in range(1, nmax)]
    v = [0] + [factorial(n - 1) for n in range(1, nmax)]
    up, vp = powers(u, nmax - 1), powers(v, d)
    labels = [(i, j) for i in range(d + 1) for j in range(d + 1)]
    raw = [product(up[i], vp[j]) for i, j in labels]
    weights = [factorial(i) * factorial(j) for i, j in labels]
    normalized = [
        [entry // weights[k] for entry in raw[k]]
        for k in range(len(raw))
    ]
    target = [sum(up[a][n] for a in range(nmax)) for n in range(nmax)]

    for rows in range(1, nmax + 1):
        for prime in (2, 3, 5, 73, 5807):
            raw_min = minimum_minor_valuation(raw, rows, prime)

            # Evaluate the exact factorial-weight formula independently on
            # the normalized columns.
            weighted_min = None
            for selected in combinations(range(len(raw)), rows):
                det = determinant(normalized, selected, rows)
                det_v = valuation(det, prime)
                if det_v is None:
                    continue
                value = det_v + sum(valuation(weights[k], prime) or 0
                                    for k in selected)
                if weighted_min is None or value < weighted_min:
                    weighted_min = value
            assert raw_min == weighted_min

            augmented_min = minimum_minor_valuation(raw + [target], rows, prime)
            affine_v = raw_min - augmented_min
            if rows < nmax:
                assert affine_v == 0
            elif prime in (73, 5807):
                assert affine_v == 1
            else:
                assert affine_v == 0

    print("PASS: factorial weights reproduce all minor valuations and affine orders")


if __name__ == "__main__":
    main()
