#!/usr/bin/env python3
"""Audit the explicit block-Hankel minor proving interior prefix independence."""

from __future__ import annotations

import argparse
from math import comb, factorial

from flint import nmod_mat


def entry(s, row, column, prime):
    u, b = row
    up, a = column
    D = 2 * s + 1
    level = D + (up - u) + (b - a)
    lower = (2 * u - b) - (2 * up - a)
    if level < 1 or lower < 0 or lower > D - a:
        return 0
    return (comb(D - a, lower)
            * pow(factorial(level) % prime, -1, prime)) % prime


def audit(s, prime):
    D = 2 * s + 1
    width = 2 * s - 2
    K = s * (s + 1)
    pairs = [(u, b) for u in range(K) for b in range(width)]
    groups = {}
    for pair in pairs:
        u, b = pair
        groups.setdefault(2 * u - b, []).append(pair)
    keys = sorted(groups)

    ordered_rows = []
    ordered_columns = []
    block_ranges = []
    offset = 0
    for key in keys:
        group = sorted(groups[key])
        ordered_rows.extend(group)
        ordered_columns.extend(reversed(group))
        block_ranges.append((key, offset, offset + len(group), group))
        offset += len(group)
    assert len(ordered_rows) == len(ordered_columns) == width * K

    matrix = nmod_mat(width * K, width * K, prime)
    for i, row in enumerate(ordered_rows):
        for j, column in enumerate(ordered_columns):
            matrix[i, j] = entry(s, row, column, prime)

    # Blocks above the h-diagonal vanish; every diagonal block is a full
    # reciprocal-factorial Hankel matrix.
    block_checks = 0
    for block_index, (key, begin, end, group) in enumerate(block_ranges):
        for earlier_begin, earlier_end in [
                (block_ranges[j][1], block_ranges[j][2])
                for j in range(block_index + 1, len(block_ranges))]:
            # row key is smaller than the later column key
            assert all(int(matrix[i, j]) == 0
                       for i in range(begin, end)
                       for j in range(earlier_begin, earlier_end))
        block = nmod_mat(end - begin, end - begin, prime)
        for i in range(end - begin):
            for j in range(end - begin):
                block[i, j] = matrix[begin + i, begin + j]
        assert block.rank() == end - begin

        u_values = [u for u, _b in group]
        base = D - (max(u_values) - min(u_values))
        assert base >= s + 3
        for i in range(end - begin):
            for j in range(end - begin):
                expected = pow(factorial(base + i + j) % prime, -1, prime)
                assert int(block[i, j]) == expected
        block_checks += 1

    assert matrix.rank() == width * K
    return {"s": s, "minor_size": width * K,
            "hankel_blocks": block_checks,
            "minimum_hankel_base": min(
                D - (max(u for u, _ in group) - min(u for u, _ in group))
                for group in groups.values()),
            "full_rank": True}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4, 5])
    parser.add_argument("--prime", type=int, default=1000003)
    args = parser.parse_args()
    for order in args.s:
        print(audit(order, args.prime), flush=True)
