#!/usr/bin/env python3
"""Measure the last-layer kernel reduction at the asymmetric crossing."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


def load_analyzer():
    path = Path(__file__).with_name("analyze-logproduct-stirling-hilbert.py")
    spec = importlib.util.spec_from_file_location("stirling_hilbert", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load_analyzer()


def crossing(degree: int) -> int:
    return (
        2 * degree * (degree + 1)
        + 1
        - (degree + 1) // 4
    )


def sparse_matrix(rows, columns: int, prime: int):
    matrix = nmod_mat(len(rows), columns, prime)
    for row_index, row in enumerate(rows):
        for column, value in row.items():
            matrix[row_index, column] = value
    return matrix


def actual_kernel(matrix: nmod_mat, prime: int):
    full, nullity = matrix.nullspace()
    kernel = nmod_mat(full.nrows(), nullity, prime)
    for row in range(full.nrows()):
        for column in range(nullity):
            kernel[row, column] = full[row, column]
    return kernel


def independent_rows(matrix: nmod_mat):
    reduced, rank = matrix.transpose().rref()
    pivots = []
    for row in range(rank):
        pivots.append(
            next(column for column in range(reduced.ncols()) if reduced[row, column])
        )
    return pivots


def submatrix_rows(matrix: nmod_mat, rows: list[int], prime: int):
    result = nmod_mat(len(rows), matrix.ncols(), prime)
    for target, source in enumerate(rows):
        for column in range(matrix.ncols()):
            result[target, column] = matrix[source, column]
    return result


def analyze(degree: int, prime: int, edge_pivots: bool = False):
    horizon = crossing(degree)
    basis, labels, rows = ANALYZER.labeled_rows(degree, horizon, prime)
    retained = [
        source for source, (i, _j, _c, _d) in enumerate(basis) if i > 0
    ]
    reindex = {source: target for target, source in enumerate(retained)}

    restricted = []
    restricted_labels = []
    for label, row in zip(labels, rows):
        new_row = {
            reindex[source]: value
            for source, value in row.items()
            if source in reindex and value
        }
        if new_row:
            restricted.append(new_row)
            restricted_labels.append(label)

    old_rows = [
        row
        for label, row in zip(restricted_labels, restricted)
        if label[0] < horizon - 1
    ]
    last_rows = [
        row
        for label, row in zip(restricted_labels, restricted)
        if label[0] == horizon - 1
    ]
    last_labels = [
        label for label in restricted_labels if label[0] == horizon - 1
    ]
    columns = len(retained)
    old_matrix = sparse_matrix(old_rows, columns, prime)
    old_rank = old_matrix.rank()
    new_rank = sparse_matrix(old_rows + last_rows, columns, prime).rank()
    predicted_kernel = columns - old_rank
    result = {
        "degree": degree,
        "crossing": horizon,
        "columns": columns,
        "old_rank": old_rank,
        "old_kernel": predicted_kernel,
        "last_raw_rows": len(last_rows),
        "last_rank_gain": new_rank - old_rank,
        "new_rank": new_rank,
        "full": new_rank == columns,
    }
    if edge_pivots:
        kernel = actual_kernel(old_matrix, prime)
        edge_indices = [
            target
            for target, source in enumerate(retained)
            if basis[source][0] == 1
        ]
        corner_indices = [
            target
            for target, source in enumerate(retained)
            if basis[source][0] == 1 and basis[source][1] == 0
        ]
        edge = submatrix_rows(kernel, edge_indices, prime)
        corner = submatrix_rows(kernel, corner_indices, prime)
        pivots = independent_rows(edge)
        corner_pivots = independent_rows(corner)
        result["edge_rank"] = edge.rank()
        result["corner_rank"] = corner.rank()
        result["edge_pivots"] = [
            basis[retained[edge_indices[pivot]]] for pivot in pivots
        ]
        if len(corner_pivots) == kernel.ncols():
            pivot_sources = [corner_indices[pivot] for pivot in corner_pivots]
            pivot_block = submatrix_rows(kernel, pivot_sources, prime)
            normalized = kernel * pivot_block.inv()
            terminal = sparse_matrix(last_rows, columns, prime) * normalized
            terminal_pivots = independent_rows(terminal)
            result["terminal_rank"] = terminal.rank()
            result["terminal_pivot_labels"] = [
                last_labels[pivot] for pivot in terminal_pivots
            ]
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--prime", type=int, default=1_000_003)
    parser.add_argument("--edge-pivots", action="store_true")
    args = parser.parse_args()
    for degree in args.degrees:
        print(analyze(degree, args.prime, args.edge_pivots), flush=True)


if __name__ == "__main__":
    main()
