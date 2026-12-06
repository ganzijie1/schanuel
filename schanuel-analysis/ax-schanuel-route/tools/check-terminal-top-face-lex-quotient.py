#!/usr/bin/env python3
"""Finite audit of the terminal non-top/top-face quotient profile."""

from __future__ import annotations

import argparse
import importlib.util
from math import comb
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


STAIR = load("check-explicit-total-degree-central-staircase.py", "top_lex_stair")


def submatrix(matrix, rows, columns, prime: int):
    return nmod_mat([[matrix[row, column] for column in columns]
                     for row in rows], prime)


def pivot_columns(matrix):
    reduced, rank = matrix.rref()
    pivots = []
    previous = -1
    for row in range(rank):
        for column in range(previous + 1, reduced.ncols()):
            if reduced[row, column]:
                pivots.append(column)
                previous = column
                break
    assert len(pivots) == rank
    return pivots, rank


def top_quotient_size(L: int) -> int:
    B, _Q, _G, surplus = STAIR.ledger(L)
    return B * B - surplus


def closed_top_quotient_formula(L: int) -> int:
    m, residue = divmod(L, 4)
    return (
        53 * m * m + 14 * m + 1 if residue == 0 else
        5 * m * m if residue == 1 else
        21 * m * m + 26 * m + 8 if residue == 2 else
        37 * m * m + 62 * m + 26
    )


def audit(L: int, prime: int):
    B, Q, G, surplus = STAIR.ledger(L)
    assert top_quotient_size(L) == closed_top_quotient_formula(L)
    _basis, labels, _unused = STAIR.BASE.central_matrix(L, prime)
    full = STAIR.node_basis(L)
    non_top = [column for column in full if column[:2] != (L, L)]
    top = [column for column in full if column[:2] == (L, L)]
    columns = non_top + top
    matrix = STAIR.node_matrix(labels, columns, prime)
    all_rows = list(range(G))
    non_top_indices = list(range(len(non_top)))

    non_top_matrix = submatrix(matrix, all_rows, non_top_indices, prime)
    row_pivots, non_top_rank = pivot_columns(non_top_matrix.transpose())
    assert non_top_rank == len(non_top)
    row_pivot_set = set(row_pivots)
    quotient_rows = [row for row in all_rows if row not in row_pivot_set]
    K = len(quotient_rows)
    assert K == B * B - surplus

    full_pivots, full_rank = pivot_columns(matrix)
    assert full_rank == G
    top_pivots = [column - len(non_top) for column in full_pivots
                  if column >= len(non_top)]
    assert top_pivots == list(range(K))

    raw_top = submatrix(
        matrix,
        quotient_rows,
        [len(non_top) + index for index in range(K)],
        prime,
    )
    raw_top_rank = raw_top.rank()
    assert raw_top_rank < K, "expected a genuine corrected lift"

    # Form the genuine quotient, then convert row vectors of node values to
    # tensor-Newton coefficients.  If values = E * coefficients for column
    # vectors, row vectors transform by (E^T)^(-1), not by E^(-1).
    pivot_non_top = submatrix(matrix, row_pivots, non_top_indices, prime)
    pivot_top = submatrix(
        matrix, row_pivots,
        [len(non_top) + index for index in range(B * B)], prime)
    quotient_non_top = submatrix(
        matrix, quotient_rows, non_top_indices, prime)
    quotient_top = submatrix(
        matrix, quotient_rows,
        [len(non_top) + index for index in range(B * B)], prime)
    schur = quotient_top - quotient_non_top * (pivot_non_top.inv() * pivot_top)
    assert schur.rank() == K

    evaluation = nmod_mat(B * B, B * B, prime)
    for u in range(B):
        for v in range(B):
            for a in range(u + 1):
                for b in range(v + 1):
                    evaluation[u * B + v, a * B + b] = (
                        comb(u, a) * comb(v, b)
                    ) % prime
    newton_coefficients = schur * evaluation.transpose().inv()
    newton_prefix = submatrix(
        newton_coefficients, list(range(K)), list(range(K)), prime)
    assert newton_prefix.rank() == K

    # Outside-prefix Newton functions vanish on every prefix node.
    for node in range(K):
        u, v = divmod(node, B)
        for label in range(K, B * B):
            a, b = divmod(label, B)
            assert a > u or (a == u and b > v)

    quotient_labels = [labels[row] for row in quotient_rows]
    assert all(q == Q - 1 for q, _n in quotient_labels)
    return {
        "L": L,
        "prime": prime,
        "rows": G,
        "surplus": surplus,
        "non_top_columns": len(non_top),
        "non_top_rank": non_top_rank,
        "top_quotient_size": K,
        "top_lex_pivots": [top[index][2:] for index in top_pivots],
        "quotient_row_labels": quotient_labels,
        "raw_top_rank": raw_top_rank,
        "corrected_top_rank": schur.rank(),
        "newton_prefix_rank": newton_prefix.rank(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[3])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for degree in args.degrees:
        print(audit(degree, args.prime), flush=True)
    print("PASS (finite audit): terminal top-face lex quotient profile")
