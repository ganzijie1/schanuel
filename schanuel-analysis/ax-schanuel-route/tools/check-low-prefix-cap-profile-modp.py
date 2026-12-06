#!/usr/bin/env python3
"""Audit the weighted current-source cap profile of the low common image.

The full common-image relation is solved only once.  For a cap U, the
parameters z representing relation vectors must satisfy H_U z = 0, where
H_U selects current source coordinates with radial index greater than U.
If L is the low-prefix image map, then

    rank(L | ker H_U) = rank([H_U; L]) - rank(H_U).

This avoids recomputing a large nullspace at every cap.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "vs_beta", HERE / "check-vs-local-beta-modp.py")
assert SPEC is not None and SPEC.loader is not None
VS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VS)


def vstack(top, bottom, prime):
    assert top.ncols() == bottom.ncols()
    out = nmod_mat(top.nrows() + bottom.nrows(), top.ncols(), prime)
    for i in range(top.nrows()):
        for j in range(top.ncols()):
            out[i, j] = top[i, j]
    for i in range(bottom.nrows()):
        for j in range(bottom.ncols()):
            out[top.nrows() + i, j] = bottom[i, j]
    return out


def profile(s, v, prime):
    B, _chart, labels, rows, matrix = VS.MODP.modular_matrix(s, prime)
    previous_indices = [i for i, label in enumerate(labels) if label[3] < v]
    current_indices = [i for i, label in enumerate(labels) if label[3] == v]
    previous = VS.select_cols(matrix, previous_indices, prime)
    current = VS.select_cols(matrix, current_indices, prime)
    relation = VS.hstack(previous, VS.neg(current, prime), prime)
    relation_kernel = relation.nullspace()[0]

    projection = nmod_mat(len(previous_indices), relation.ncols(), prime)
    for i in range(len(previous_indices)):
        projection[i, i] = 1
    common_image = previous * projection * relation_kernel

    height = 2 * (s - v) + 1
    ferrers = VS.stages(s, v, B)
    first_saturated_q = min(row[0] for row in ferrers[height - 1])
    low_indices = [i for i, row in enumerate(rows)
                   if row[0] < first_saturated_q]
    low_map = VS.select_rows(common_image, low_indices, prime)

    current_parameter_map = nmod_mat(
        len(current_indices), relation_kernel.ncols(), prime)
    offset = len(previous_indices)
    for i in range(len(current_indices)):
        for j in range(relation_kernel.ncols()):
            current_parameter_map[i, j] = relation_kernel[offset + i, j]

    current_labels = [labels[i] for i in current_indices]
    ranks = []
    for cap in range(B):
        high = [i for i, label in enumerate(current_labels)
                if label[0] > cap]
        high_map = VS.select_rows(current_parameter_map, high, prime)
        restricted_rank = (vstack(high_map, low_map, prime).rank()
                           - high_map.rank())
        ranks.append(restricted_rank)

    increments = []
    old = 0
    for cap, rank in enumerate(ranks):
        if rank != old:
            increments.append((cap, rank - old, rank))
        old = rank
    q = s - v
    expected = 4 * q * (2 * q + 1)
    assert ranks[-1] == expected, (s, v, ranks[-1], expected)
    return {
        "s": s,
        "v": v,
        "q": q,
        "height": height,
        "expected_total": expected,
        "increments": increments,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pairs", nargs="*", default=["2:1", "3:1"])
    parser.add_argument("--prime", type=int, default=1000003)
    args = parser.parse_args()
    for pair in args.pairs:
        s, v = map(int, pair.split(":"))
        print(profile(s, v, args.prime), flush=True)

