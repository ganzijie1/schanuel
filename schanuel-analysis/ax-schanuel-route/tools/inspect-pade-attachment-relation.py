#!/usr/bin/env python3
"""Inspect the first matrix-polynomial relations in the Pade attachment quotient.

This is a diagnostic companion to check-pade-chain-attachment-profile-modp.py.
It replaces the Pade base by an actual column basis, uses the independent
Krylov prefix as quotient coordinates, and prints the coefficient-block
ranks of the first relation.  No rank formula is assumed in the construction.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "attachment", HERE / "check-pade-chain-attachment-profile-modp.py")
assert SPEC is not None and SPEC.loader is not None
ATT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ATT)
VS = ATT.VS


def pivot_columns(a):
    reduced, rank = a.rref()
    return [next(j for j in range(reduced.ncols()) if reduced[i, j])
            for i in range(rank)]


def column_basis(a, prime):
    return VS.select_cols(a, pivot_columns(a), prime)


def pivot_rows(a):
    return pivot_columns(a.transpose())


def select_rows(a, indices, prime):
    out = nmod_mat(len(indices), a.ncols(), prime)
    for i, old in enumerate(indices):
        for j in range(a.ncols()):
            out[i, j] = a[old, j]
    return out


def residual_system(s, prime):
    B, _chart, labels, _rows, matrix = VS.MODP.modular_matrix(s, prime)
    D = 2 * s + 1
    index = {label: i for i, label in enumerate(labels)}
    v0 = [i for i, label in enumerate(labels) if label[3] == 0]
    interior_v1 = [i for i, label in enumerate(labels)
                   if label[3] == 1 and label[2] == 0
                   and label[1] <= 2 * s - 3]
    base = column_basis(VS.select_cols(matrix, v0 + interior_v1, prime), prime)

    packets = []
    for u in range(B):
        packet = nmod_mat(matrix.nrows(), 2 * s, prime)
        column = 0
        for m in range(1, s + 1):
            pairs = [
                ((u, D - m, m, 0), (u, D - m - 1, m - 1, 1)),
                ((u, D - 1 - m, m, 0),
                 (u, D - m - 2, m - 1, 1)),
            ]
            for level0, level1 in pairs:
                j0, j1 = index[level0], index[level1]
                for i in range(matrix.nrows()):
                    packet[i, column] = matrix[i, j0] - 2 * matrix[i, j1]
                column += 1
        packets.append(packet)
    return base, packets


def signed_matrix(a, prime):
    half = prime // 2
    return [[(lambda value: value - prime if value > half else value)(int(a[i, j]))
             for j in range(a.ncols())] for i in range(a.nrows())]


def inspect(s, prime, detail=False):
    base, packets = residual_system(s, prime)
    length_floor = (2 * s * s - s + 3) // 2
    prefix = base
    for u in range(length_floor):
        prefix = VS.hstack(prefix, packets[u], prime)
    assert prefix.rank() == prefix.ncols()

    # Express the first possibly dependent packet modulo the independent
    # prefix.  For odd s it is wholly dependent; for even s only half is.
    joined = VS.hstack(prefix, packets[length_floor], prime)
    joined_pivots = pivot_columns(joined)
    new_local = [j - prefix.ncols() for j in joined_pivots
                 if j >= prefix.ncols()]
    augmented = prefix
    if new_local:
        augmented = VS.hstack(
            augmented, VS.select_cols(packets[length_floor], new_local, prime),
            prime)
    rows = pivot_rows(augmented)
    square = select_rows(augmented, rows, prime)
    assert square.nrows() == square.ncols() and square.det()
    inverse = square.inv()

    coordinates = inverse * select_rows(packets[length_floor], rows, prime)
    residual_start = base.ncols()
    block_ranks = []
    block_nonzeros = []
    block_row_supports = []
    block_column_supports = []
    lower_blocks = []
    for u in range(length_floor):
        lo = residual_start + 2 * s * u
        block = select_rows(coordinates, list(range(lo, lo + 2 * s)), prime)
        block_ranks.append(block.rank())
        block_nonzeros.append(sum(1 for i in range(block.nrows())
                                  for j in range(block.ncols())
                                  if block[i, j]))
        block_row_supports.append(
            [i for i in range(block.nrows())
             if any(block[i, j] for j in range(block.ncols()))])
        block_column_supports.append(
            [j for j in range(block.ncols())
             if any(block[i, j] for i in range(block.nrows()))])
        if detail and block.rank():
            lower_blocks.append((u, signed_matrix(block, prime)))

    leading = select_rows(
        coordinates,
        list(range(prefix.ncols(), augmented.ncols())), prime)
    report = {
        "s": s,
        "prime": prime,
        "floor_length": length_floor,
        "base_rank": base.ncols(),
        "new_columns_at_floor": new_local,
        "leading_coordinate_rank": leading.rank(),
        "lower_block_ranks": block_ranks,
        "lower_block_nonzeros": block_nonzeros,
        "nonzero_block_row_supports": [
            (u, support) for u, support in enumerate(block_row_supports)
            if support],
        "nonzero_block_column_supports": [
            (u, support) for u, support in enumerate(block_column_supports)
            if support],
    }
    if detail:
        report["nonzero_lower_blocks"] = lower_blocks
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4])
    parser.add_argument("--prime", type=int, default=1009)
    parser.add_argument("--detail", action="store_true")
    args = parser.parse_args()
    for value in args.s:
        print(inspect(value, args.prime, args.detail), flush=True)
