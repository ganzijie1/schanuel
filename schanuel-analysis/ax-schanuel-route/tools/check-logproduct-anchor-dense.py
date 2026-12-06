"""Faster boundary scans for the log-product relative-anchor matrix."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np


MODULE_PATH = Path(__file__).with_name("check-logproduct-anchor-rank.py")
SPEC = importlib.util.spec_from_file_location("logproduct_anchor_rank", MODULE_PATH)
MODEL = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODEL)


def dense_rank(rows: list[dict[int, int]], columns: int, prime: int) -> int:
    matrix = np.zeros((len(rows), columns), dtype=np.int64)
    for row_index, row in enumerate(rows):
        if row:
            indices = np.fromiter(row.keys(), dtype=np.int64)
            values = np.fromiter(row.values(), dtype=np.int64)
            matrix[row_index, indices] = values

    rank = 0
    for column in range(columns):
        candidates = np.flatnonzero(matrix[rank:, column])
        if not len(candidates):
            continue
        pivot = rank + int(candidates[0])
        if pivot != rank:
            matrix[[rank, pivot]] = matrix[[pivot, rank]]
        inverse = pow(int(matrix[rank, column]), -1, prime)
        matrix[rank] = matrix[rank] * inverse % prime
        factors = matrix[rank + 1 :, column].copy()
        nonzero = np.flatnonzero(factors)
        if len(nonzero):
            target = rank + 1 + nonzero
            matrix[target] = (
                matrix[target] - factors[nonzero, None] * matrix[rank]
            ) % prime
        rank += 1
        if rank == len(rows):
            break
    return rank


def check_case(degree: int, centers: int, jets: int, prime: int = 1_000_003):
    basis, rows = MODEL.jet_rows(degree, centers, jets, prime)
    anchor = MODEL.anchor_row(basis, prime)
    rank = dense_rank(rows, len(basis), prime)
    augmented_rank = dense_rank(rows + [anchor], len(basis), prime)
    return {
        "degree": degree,
        "centers": centers,
        "jets": jets,
        "columns": len(basis),
        "rows": len(rows),
        "rank": rank,
        "kernel": len(basis) - rank,
        "anchor_independent": augmented_rank == rank + 1,
    }


def main():
    scans = [
        (2, 2, range(3, 9)),
        (3, 2, range(4, 11)),
        (3, 3, range(3, 9)),
        (4, 2, range(6, 11)),
    ]
    saw_superlinear = False
    for degree, centers, jet_values in scans:
        print("SCAN", degree, centers, flush=True)
        for jets in jet_values:
            result = check_case(degree, centers, jets)
            print(result, flush=True)
            if result["kernel"] > 0:
                assert result["anchor_independent"], result
                saw_superlinear |= jets > degree
            else:
                break
    assert saw_superlinear
    print("dense log-product anchor boundary scans passed")


if __name__ == "__main__":
    main()
