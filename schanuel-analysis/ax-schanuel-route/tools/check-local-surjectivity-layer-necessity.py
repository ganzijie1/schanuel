#!/usr/bin/env python3
"""Audit which lower Hermite levels are needed by the first beta block."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "local", HERE / "check-local-surjectivity-modp.py")
assert SPEC is not None and SPEC.loader is not None
LOCAL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(LOCAL)


def first_block_rank(data, s, v, levels, prime):
    B, _chart, labels, rows, matrix = data
    previous_indices = [i for i, label in enumerate(labels)
                        if label[3] in levels]
    current_indices = [i for i, label in enumerate(labels)
                       if label[3] == v]
    previous = LOCAL.select_cols(matrix, previous_indices, prime)
    current = LOCAL.select_cols(matrix, current_indices, prime)
    relation = LOCAL.hstack(previous, current * (-1), prime)
    kernel, _ = relation.nullspace()
    projection = nmod_mat(len(previous_indices), relation.ncols(), prime)
    for i in range(len(previous_indices)):
        projection[i, i] = 1
    stage = LOCAL.ferrers_stages(s, v, B)[0]
    stage_indices = [rows.index(row) for row in stage]
    beta = LOCAL.select_rows(previous * projection * kernel,
                             stage_indices, prime)
    return beta.rank(), beta.nrows()


def audit(s, prime):
    data = LOCAL.modular_matrix(s, prime)
    reports = []
    for v in range(2, s + 1):
        complete = tuple(range(v))
        complete_rank = first_block_rank(data, s, v, complete, prime)
        rational = first_block_rank(data, s, v, (0,), prime)
        adjacent = first_block_rank(data, s, v, (v - 1,), prime)
        deletions = {
            dropped: first_block_rank(
                data, s, v,
                tuple(level for level in complete if level != dropped),
                prime,
            )[0]
            for dropped in complete
        }
        reports.append({
            "v": v,
            "complete_rank": complete_rank,
            "rational_only_rank": rational,
            "adjacent_only_rank": adjacent,
            "rank_after_dropping_one_level": deletions,
        })
    return {"s": s, "prime": prime, "reports": reports}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[3, 4])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for page in args.pages:
        print(audit(page, args.prime), flush=True)
