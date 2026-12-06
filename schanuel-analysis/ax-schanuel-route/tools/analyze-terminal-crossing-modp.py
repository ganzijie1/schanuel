"""Analyze the terminal spectral crossing over a finite field."""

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


def dense_rows(rows, columns: int):
    dense = [[0] * columns for _ in rows]
    for row_index, row in enumerate(rows):
        for column, value in row.items():
            dense[row_index][column] = value
    return dense


def sparse_matrix(rows, columns: int, prime: int):
    matrix = nmod_mat(len(rows), columns, prime)
    for row_index, row in enumerate(rows):
        for column, value in row.items():
            matrix[row_index, column] = value
    return matrix


def analyze(degree: int, jets: int, prime: int, scan_windows: bool, brief: bool = False):
    basis, labels, rows = ANALYZER.labeled_rows(degree, jets + 1, prime)
    old_indices = [index for index, (order, _n) in enumerate(labels) if order < jets]
    new_indices = [index for index, (order, _n) in enumerate(labels) if order == jets]
    old = sparse_matrix([rows[index] for index in old_indices], len(basis), prime)
    kernel, nullity = old.nullspace()
    new = sparse_matrix([rows[index] for index in new_indices], len(basis), prime)
    crossing = new * kernel

    reduced, rank = crossing.transpose().rref()
    pivot_rows = []
    for row in range(rank):
        pivot_rows.append(next(column for column in range(crossing.nrows()) if reduced[row, column]))

    result = {
        "degree": degree,
        "jets": jets,
        "prime": prime,
        "old_rank": old.rank(),
        "kernel_dimension": nullity,
        "new_row_count": len(new_indices),
        "crossing_rank": crossing.rank(),
        "pivot_exponents": [labels[new_indices[row]][1] for row in pivot_rows],
    }
    if not brief:
        old_parity_ranks = {}
        for parity in (0, 1):
            selected = [
                rows[index] for index in old_indices if labels[index][1] % 2 == parity
            ]
            old_parity_ranks["even" if parity == 0 else "odd"] = sparse_matrix(
                selected, len(basis), prime
            ).rank()
        result["old_parity_row_ranks"] = old_parity_ranks
        walk_parity_ranks = {}
        for parity in (0, 1):
            selected = [
                rows[index]
                for index in old_indices
                if sum(labels[index]) % 2 == parity
            ]
            walk_parity_ranks["even" if parity == 0 else "odd"] = sparse_matrix(
                selected, len(basis), prime
            ).rank()
        result["old_walk_parity_ranks"] = walk_parity_ranks
    parity_ranks = {}
    parity_pivots = {}
    for parity in (0, 1):
        selected = [
            row for row, index in enumerate(new_indices)
            if labels[index][1] % 2 == parity
        ]
        parity_matrix = nmod_mat([
            [int(crossing[row, column]) for column in range(crossing.ncols())]
            for row in selected
        ], prime)
        parity_name = "even" if parity == 0 else "odd"
        parity_ranks[parity_name] = parity_matrix.rank()
        parity_reduced, parity_rank = parity_matrix.transpose().rref()
        local_pivots = []
        for row in range(parity_rank):
            local_pivots.append(next(
                column
                for column in range(parity_matrix.nrows())
                if parity_reduced[row, column]
            ))
        parity_pivots[parity_name] = [
            labels[new_indices[selected[local]]][1] for local in local_pivots
        ]
    result["parity_row_ranks"] = parity_ranks
    result["parity_pivot_exponents"] = parity_pivots

    trace_image = 0
    block = 2 * degree + 1
    for order in range(jets):
        relation_block = order // block
        depth = (3 * relation_block + 1) // 2
        left = -degree - order + depth
        right = degree + order - depth
        trace_image += sum(1 if exponent % 2 == 0 else -1 for exponent in range(left, right + 1))
    trace_kernel = (1 if degree % 2 == 0 else 0) - trace_image
    even_quota = (nullity + trace_kernel) // 2
    odd_quota = (nullity - trace_kernel) // 2
    relation_block = jets // block
    depth = (3 * relation_block + 1) // 2
    left = -degree - jets + depth
    right = degree + jets - depth
    base = left
    if trace_kernel > 0 and base % 2:
        base += 1
    elif trace_kernel < 0 and base % 2 == 0:
        base += 1
    comb_exponents = set(
        [n for n in range(base, right + 1) if n % 2 == 0][:even_quota]
        + [n for n in range(base, right + 1) if n % 2 != 0][:odd_quota]
    )
    comb_rows = [
        row for row, index in enumerate(new_indices)
        if labels[index][1] in comb_exponents
    ]
    comb_matrix = nmod_mat([
        [int(crossing[row, column]) for column in range(crossing.ncols())]
        for row in comb_rows
    ], prime)
    result["quota_comb_exponents"] = sorted(comb_exponents)
    result["quota_comb_rank"] = comb_matrix.rank()

    if scan_windows:
        nonsingular = []
        for start in range(crossing.nrows() - nullity + 1):
            window = nmod_mat([
                [int(crossing[row, column]) for column in range(crossing.ncols())]
                for row in range(start, start + nullity)
            ], prime)
            if window.rank() == nullity:
                nonsingular.append((
                    labels[new_indices[start]][1],
                    labels[new_indices[start + nullity - 1]][1],
                ))
        result["nonsingular_consecutive_windows"] = nonsingular
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, required=True)
    parser.add_argument("--jets", type=int, required=True)
    parser.add_argument("--prime", type=int, default=1_000_003)
    parser.add_argument("--scan-windows", action="store_true")
    parser.add_argument("--brief", action="store_true")
    args = parser.parse_args()
    for key, value in analyze(args.degree, args.jets, args.prime, args.scan_windows, args.brief).items():
        print(f"{key}: {value}", flush=True)


if __name__ == "__main__":
    main()
