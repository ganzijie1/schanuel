#!/usr/bin/env python3
"""Rank profiles for consecutive proper subrectangles of the missing edge."""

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


def full_crossing(degree: int) -> int:
    return 2 * degree * (degree + 1) + 1 - (degree + 1) // 4


def predicted_crossing(degree: int, width: int) -> int:
    block = 2 * degree + 1
    columns = width * (degree + 1) * block * block
    rank = 0
    order = 0
    while rank < columns:
        relation_block = order // block
        depth = (3 * relation_block + 1) // 2
        rank += width + degree + 2 * order - 2 * depth
        order += 1
    return order


def analyze(degree: int, prime: int):
    horizon = full_crossing(degree)
    basis, labels, rows = ANALYZER.labeled_rows(degree, horizon, prime)
    results = []
    for lower_i in range(1, degree + 1):
        retained = [
            source for source, label in enumerate(basis) if label[0] >= lower_i
        ]
        reindex = {source: target for target, source in enumerate(retained)}
        transpose = [[0] * len(rows) for _ in retained]
        for row_index, row in enumerate(rows):
            for source, value in row.items():
                target = reindex.get(source)
                if target is not None:
                    transpose[target][row_index] = value
        reduced, rank = nmod_mat(transpose, prime).rref()
        pivots = [
            next(column for column in range(len(rows)) if reduced[row, column])
            for row in range(rank)
        ]
        saturation = max(labels[pivot][0] for pivot in pivots) + 1
        width = degree - lower_i + 1
        results.append(
            {
                "width": width,
                "columns": len(retained),
                "rank": rank,
                "predicted_crossing": predicted_crossing(degree, width),
                "saturation": saturation,
                "margin_to_full_pre_crossing": horizon - 1 - saturation,
            }
        )
    return {"degree": degree, "full_crossing": horizon, "rectangles": results}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[2, 3, 4])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for degree in args.degrees:
        print(analyze(degree, args.prime), flush=True)


if __name__ == "__main__":
    main()
