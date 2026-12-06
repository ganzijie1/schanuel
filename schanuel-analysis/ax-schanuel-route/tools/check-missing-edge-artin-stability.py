#!/usr/bin/env python3
"""Test whether the pre-crossing missing-edge row space is a source submodule."""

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
    return 2 * degree * (degree + 1) + 1 - (degree + 1) // 4


def sparse_matrix(rows, columns: int, prime: int):
    matrix = nmod_mat(len(rows), columns, prime)
    for row_index, row in enumerate(rows):
        for column, value in row.items():
            matrix[row_index, column] = value
    return matrix


def restricted_rows(degree: int, prime: int):
    horizon = crossing(degree)
    basis, labels, rows = ANALYZER.labeled_rows(degree, horizon, prime)
    retained = [source for source, label in enumerate(basis) if label[0] > 0]
    reindex = {source: target for target, source in enumerate(retained)}
    restricted = []
    for label, row in zip(labels, rows):
        if label[0] >= horizon - 1:
            continue
        restricted.append(
            {
                reindex[source]: value
                for source, value in row.items()
                if source in reindex and value
            }
        )
    return [basis[source] for source in retained], restricted


def multiplication_targets(basis, degree: int, generator: str):
    index = {label: column for column, label in enumerate(basis)}
    targets = [None] * len(basis)
    for column, (i, j, first, second) in enumerate(basis):
        target = None
        if generator == "i" and i < degree:
            target = (i + 1, j, first, second)
        elif generator == "j" and j < degree:
            target = (i, j + 1, first, second)
        elif generator == "c" and first < 2 * degree:
            target = (i, j, first + 1, second)
        elif generator == "d" and second < 2 * degree:
            target = (i, j, first, second + 1)
        if target is not None:
            targets[column] = index[target]
    return targets


def pullback_row(row, targets, prime: int):
    return {
        source: row[target] % prime
        for source, target in enumerate(targets)
        if target is not None and row.get(target, 0) % prime
    }


def sum_rows(rows, prime: int):
    result = {}
    for row in rows:
        for column, value in row.items():
            result[column] = (result.get(column, 0) + value) % prime
            if not result[column]:
                del result[column]
    return result


def analyze(degree: int, prime: int):
    basis, rows = restricted_rows(degree, prime)
    columns = len(basis)
    base = sparse_matrix(rows, columns, prime)
    rank = base.rank()
    generators = ("i", "j", "c", "d")
    transformed = {}
    gains = {}
    for generator in generators:
        targets = multiplication_targets(basis, degree, generator)
        transformed[generator] = [
            pullback_row(row, targets, prime) for row in rows
        ]
        gains[generator] = (
            sparse_matrix(rows + transformed[generator], columns, prime).rank()
            - rank
        )

    lefschetz = [
        sum_rows(
            [transformed[generator][row] for generator in generators], prime
        )
        for row in range(len(rows))
    ]
    gains["i+j+c+d"] = (
        sparse_matrix(rows + lefschetz, columns, prime).rank() - rank
    )
    return {
        "degree": degree,
        "crossing": crossing(degree),
        "columns": columns,
        "rank_before_last_layer": rank,
        "residual_kernel": columns - rank,
        "dual_action_rank_gains": gains,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for degree in args.degrees:
        print(analyze(degree, args.prime), flush=True)


if __name__ == "__main__":
    main()
