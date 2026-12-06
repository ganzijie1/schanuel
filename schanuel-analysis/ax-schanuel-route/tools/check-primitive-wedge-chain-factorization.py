#!/usr/bin/env python3
"""Audit the global chain-triangular factorization of the primitive wedge."""

from __future__ import annotations

import argparse
import importlib.util
from math import comb
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ladder", HERE / "check-primitive-wedge-unit-pivot-ladder.py")
assert SPEC is not None and SPEC.loader is not None
LADDER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(LADDER)


def chain_nodes(m):
    return ([(0, x) for x in range(m, -1, -1)]
            + [(1, x) for x in range(m + 1)])


def canonical_row(m, beta, x, p, epsilon):
    d = m - p - x if beta == 0 else m - p + x + 1
    assert d >= 0
    return epsilon, d % 2, p, d // 2


def audit(s):
    matrix, rows, columns = LADDER.primitive_data(s)
    row_pos = {key: i for i, key in enumerate(rows)}
    column_pos = {key: j for j, key in enumerate(columns)}
    m = s - 3
    nodes = chain_nodes(m)
    node_pos = {node: i for i, node in enumerate(nodes)}

    ordered_rows = []
    ordered_columns = []
    for beta, x in nodes:
        for p in range(m - x + 1):
            for epsilon in range(2):
                ordered_rows.append(canonical_row(m, beta, x, p, epsilon))
                ordered_columns.append((epsilon, beta, p, x))
    assert len(ordered_rows) == len(set(ordered_rows)) == len(rows)
    assert len(ordered_columns) == len(set(ordered_columns)) == len(columns)
    assert set(ordered_rows) == set(rows)
    assert set(ordered_columns) == set(columns)

    # Every block strictly below the chain diagonal vanishes.
    support_checks = 0
    for source_beta, source_x in nodes:
        source = node_pos[(source_beta, source_x)]
        for target_beta, target_x in nodes[:source]:
            for p in range(m - source_x + 1):
                for epsilon in range(2):
                    row = canonical_row(m, source_beta, source_x, p, epsilon)
                    for q in range(m - target_x + 1):
                        for delta in range(2):
                            column = (delta, target_beta, q, target_x)
                            assert int(matrix[row_pos[row], column_pos[column]]) == 0
                            support_checks += 1

    # Each diagonal chain is the same Pascal matrix on both parity diagonals.
    chain_checks = 0
    for beta, x in nodes:
        R = 2 * s + 1 if beta == 0 else 2 * s - x
        T = s if beta == 0 else s - x - 1
        length = m - x + 1
        for p in range(length):
            for q in range(length):
                block = [[int(matrix[
                    row_pos[canonical_row(m, beta, x, p, epsilon)],
                    column_pos[(delta, beta, q, x)]])
                          for delta in range(2)] for epsilon in range(2)]
                scalar = comb(R + p, q)
                upper = scalar * 2 * (T - q) * (R + p - q)
                assert block == [[scalar, upper], [0, scalar]]
                chain_checks += 1

    def inversions(permutation):
        return sum(permutation[i] > permutation[j]
                   for i in range(len(permutation))
                   for j in range(i + 1, len(permutation)))

    row_permutation = [row_pos[key] for key in ordered_rows]
    column_permutation = [column_pos[key] for key in ordered_columns]
    row_inversions = inversions(row_permutation)
    column_inversions = inversions(column_permutation)
    predicted_rows = 1 + sum(comb(2 * k + 3, 3) for k in range(1, m + 1))
    predicted_columns = 12 * comb(m + 3, 4)
    assert row_inversions == predicted_rows
    assert column_inversions == predicted_columns
    assert row_inversions % 2 == ((s - 1) // 2) % 2
    assert column_inversions % 2 == 0
    return {"s": s, "chains": len(nodes),
            "zero_block_entries": support_checks,
            "pascal_hermite_blocks": chain_checks,
            "row_inversions": row_inversions,
            "column_inversions": column_inversions,
            "determinant_sign": (-1) ** ((s - 1) // 2)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[3, 4, 5, 6, 7])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
