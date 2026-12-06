#!/usr/bin/env python3
"""Test whether the cleared-denominator high tail sees the missing-chart prefix."""

from __future__ import annotations

import argparse
from math import comb, factorial

from flint import nmod_mat


def polynomial_entry(D, a, r, level, degree, prime):
    if level < 1:
        return 0
    wanted = degree - (2 * level + a + r)
    if wanted < 0:
        return 0
    value = 0
    for i in range(r + 1):
        j = wanted - i
        if 0 <= j <= D - a:
            value += comb(r, i) * 2 ** (r - i) * comb(D - a, j)
    return value * pow(factorial(level) % prime, -1, prime) % prime


def audit(s, prime):
    D = 2 * s + 1
    B = s * s + 3 * s + 1
    maximum_degree = 2 * s * (s + 2) + 1
    tail_start = 4 * s + 2
    length_floor = (2 * s * s - s + 3) // 2
    interior = [(a, 0) for a in range(2 * s - 2)]
    missing = []
    for m in range(1, s + 1):
        missing.extend([(2 * s - m, m - 1),
                        (2 * s - m - 1, m - 1)])

    rows = [(alpha, degree)
            for degree in range(tail_start, maximum_degree + 1)
            for alpha in range(degree - (B - 1), degree + 1)]
    labels = [("interior", u, a, r)
              for u in range(B) for a, r in interior]
    labels.extend(("missing", u, a, r)
                  for u in range(length_floor + 1) for a, r in missing)
    matrix = nmod_mat(len(rows), len(labels), prime)
    for i, (alpha, degree) in enumerate(rows):
        for j, (_kind, u, a, r) in enumerate(labels):
            level = alpha + u - a
            matrix[i, j] = polynomial_entry(
                D, a, r, level, degree, prime)

    interior_count = B * len(interior)
    base = nmod_mat(len(rows), interior_count, prime)
    for i in range(len(rows)):
        for j in range(interior_count):
            base[i, j] = matrix[i, j]
    base_rank = base.rank()
    increments = []
    previous = base_rank
    for packet_count in range(1, length_floor + 2):
        width = interior_count + packet_count * 2 * s
        prefix = nmod_mat(len(rows), width, prime)
        for i in range(len(rows)):
            for j in range(width):
                prefix[i, j] = matrix[i, j]
        rank = prefix.rank()
        increments.append(rank - previous)
        previous = rank

    expected = [2 * s] * length_floor
    expected.append(0 if s % 2 else s)
    assert increments == expected
    return {"s": s, "tail_rows": len(rows),
            "interior_tail_rank": base_rank,
            "floor_length": length_floor,
            "packet_increments": increments,
            "high_tail_suffices": True}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4])
    parser.add_argument("--prime", type=int, default=1009)
    args = parser.parse_args()
    for order in args.s:
        print(audit(order, args.prime), flush=True)
