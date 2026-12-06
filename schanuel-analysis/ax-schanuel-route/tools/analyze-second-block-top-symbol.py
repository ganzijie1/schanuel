"""Inspect the new relation symbols in the second radial block."""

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


def relation_kernel(degree: int, jets: int, prime: int):
    basis, labels, rows = ANALYZER.labeled_rows(degree, jets, prime)
    matrix = [[0] * len(rows) for _ in basis]
    for row_index, row in enumerate(rows):
        for column, value in row.items():
            matrix[column][row_index] = value
    kernel, nullity = nmod_mat(matrix, prime).nullspace()
    return labels, kernel, nullity


def centered(value: int, prime: int) -> int:
    return value - prime if value > prime // 2 else value


def top_symbol(degree: int, jets: int, prime: int):
    labels, kernel, nullity = relation_kernel(degree, jets, prime)
    top_order = jets - 1
    top_indices = [
        index for index, (order, _exponent) in enumerate(labels)
        if order == top_order
    ]
    projected = nmod_mat(
        [
            [int(kernel[index, column]) for index in top_indices]
            for column in range(nullity)
        ],
        prime,
    )
    reduced, rank = projected.rref()
    basis_rows = []
    for row in range(rank):
        support = [
            (labels[top_indices[column]][1], centered(int(reduced[row, column]), prime))
            for column in range(len(top_indices))
            if reduced[row, column]
        ]
        basis_rows.append(support)
    return {
        "degree": degree,
        "block": 2 * degree + 1,
        "jets": jets,
        "top_order": top_order,
        "relation_nullity": nullity,
        "top_symbol_rank": rank,
        "top_symbol_basis": basis_rows,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3])
    parser.add_argument("--prime", type=int, default=1_000_003)
    parser.add_argument("--all-orders", action="store_true")
    parser.add_argument("--through-block", type=int, default=1)
    args = parser.parse_args()
    for degree in args.degrees:
        block = 2 * degree + 1
        orders = (
            range(block + 1, (args.through_block + 1) * block + 1)
            if args.all_orders
            else [(args.through_block + 1) * block]
        )
        for jets in orders:
            print(top_symbol(degree, jets, args.prime), flush=True)


if __name__ == "__main__":
    main()
