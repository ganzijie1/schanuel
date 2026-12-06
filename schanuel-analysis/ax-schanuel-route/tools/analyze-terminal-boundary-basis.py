#!/usr/bin/env python3
"""Normalize the terminal kernel by amplitude-boundary source coordinates."""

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


def load_staircase():
    path = Path(__file__).with_name("analyze-newton-staircase.py")
    spec = importlib.util.spec_from_file_location("newton_staircase", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load_analyzer()
STAIRCASE = load_staircase()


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
        pivot = next(column for column in range(reduced.ncols()) if reduced[row, column])
        pivots.append(pivot)
    return pivots


def submatrix_rows(matrix: nmod_mat, rows: list[int], prime: int):
    result = nmod_mat(len(rows), matrix.ncols(), prime)
    for target, source in enumerate(rows):
        for column in range(matrix.ncols()):
            result[target, column] = matrix[source, column]
    return result


def edge_saturation_order(basis, labels, rows, degree: int, prime: int):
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
            if source in reindex
        }
        if new_row:
            restricted.append(new_row)
            restricted_labels.append(label)
    pivots = ANALYZER.column_rank_profile(restricted, len(retained), prime)
    if len(pivots) != len(retained):
        return None, len(pivots), len(retained)
    return max(restricted_labels[index][0] for index in pivots) + 1, len(pivots), len(retained)


def analyze(degree: int, jets: int, prime: int, saturation: bool = False):
    basis, labels, rows = ANALYZER.labeled_rows(degree, jets + 1, prime)
    old = sparse_matrix(
        [row for label, row in zip(labels, rows) if label[0] < jets],
        len(basis),
        prime,
    )
    kernel = actual_kernel(old, prime)

    edge_sets = {
        "left": [n for n, (i, _j, _c, _d) in enumerate(basis) if i == 0],
        "right": [n for n, (i, _j, _c, _d) in enumerate(basis) if i == degree],
        "bottom": [n for n, (_i, j, _c, _d) in enumerate(basis) if j == 0],
        "top": [n for n, (_i, j, _c, _d) in enumerate(basis) if j == degree],
    }
    union = sorted(set().union(*edge_sets.values()))
    ranks = {
        name: submatrix_rows(kernel, indices, prime).rank()
        for name, indices in edge_sets.items()
    }
    boundary = submatrix_rows(kernel, union, prime)
    ranks["union"] = boundary.rank()

    local_pivots = independent_rows(boundary)
    pivot_sources = [union[index] for index in local_pivots]
    normalized = None
    crossing_density = None
    selected_rank = None
    selected_shape = None
    pivot_labels = [basis[index] for index in pivot_sources]
    if len(pivot_sources) == kernel.ncols():
        pivot_block = submatrix_rows(kernel, pivot_sources, prime)
        normalized = kernel * pivot_block.inv()
        selected_rows, _data = STAIRCASE.selected_rows(degree)
        selected_terminal = set(
            label for label in selected_rows if label[0] == jets
        )
        terminal_rows = [
            row for label, row in zip(labels, rows)
            if label in selected_terminal
        ]
        crossing = sparse_matrix(terminal_rows, len(basis), prime) * normalized
        nonzero = sum(
            1
            for row in range(crossing.nrows())
            for column in range(crossing.ncols())
            if crossing[row, column]
        )
        selected_shape = (crossing.nrows(), crossing.ncols())
        selected_rank = crossing.rank()
        crossing_density = nonzero / max(1, crossing.nrows() * crossing.ncols())

    saturation_data = None
    if saturation:
        saturation_data = edge_saturation_order(
            basis, labels, rows, degree, prime
        )
    return {
        "kernel": kernel.ncols(),
        "ranks": ranks,
        "pivot_labels": pivot_labels,
        "selected_shape": selected_shape,
        "selected_rank": selected_rank,
        "crossing_density": crossing_density,
        "edge_saturation": saturation_data,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, required=True)
    parser.add_argument("--jets", type=int, required=True)
    parser.add_argument("--prime", type=int, default=1_000_003)
    parser.add_argument("--saturation", action="store_true")
    args = parser.parse_args()
    result = analyze(args.degree, args.jets, args.prime, args.saturation)
    print(f"L={args.degree} Q={args.jets} kernel={result['kernel']}")
    print(f"boundary ranks={result['ranks']}")
    print(f"boundary pivot labels={result['pivot_labels']}")
    print(
        f"selected crossing shape={result['selected_shape']} "
        f"rank={result['selected_rank']} density={result['crossing_density']}"
    )
    if result["edge_saturation"] is not None:
        print(f"missing-edge saturation={result['edge_saturation']}")
