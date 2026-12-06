#!/usr/bin/env python3
"""Audit terminal-supported common images on the base page (s,v)=(q+1,1)."""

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


def profile(q, prime):
    s, v = q + 1, 1
    B, _chart, labels, rows, matrix = VS.MODP.modular_matrix(s, prime)
    low_indices = [i for i, row in enumerate(rows) if row[0] < B - 2]
    target = 4 * (2 * q + 1)
    dimensions = []

    for width in range(1, B + 1):
        previous_indices = [i for i, label in enumerate(labels)
                            if label[3] == 0 and label[0] >= B - width]
        current_indices = [i for i, label in enumerate(labels)
                           if label[3] == 1 and label[0] >= B - width]
        previous = VS.select_cols(matrix, previous_indices, prime)
        current = VS.select_cols(matrix, current_indices, prime)
        relation = VS.hstack(previous, VS.neg(current, prime), prime)
        relation_kernel = relation.nullspace()[0]
        projection = nmod_mat(len(previous_indices), relation.ncols(), prime)
        for i in range(len(previous_indices)):
            projection[i, i] = 1
        common_image = previous * projection * relation_kernel
        low_map = VS.select_rows(common_image, low_indices, prime)
        terminal_parameters = low_map.nullspace()[0]
        dimension = (common_image * terminal_parameters).rank()
        dimensions.append(dimension)
        if dimension == target:
            break

    expected = [0, 2 * q + 2, 4 * q + 3]
    for _ in range(q):
        expected.extend((expected[-1] + 1,
                         expected[-1] + 2,
                         expected[-1] + 4))
    expected.extend((expected[-1], expected[-1] + 1))
    assert len(expected) == 3 * q + 5
    assert expected[-1] == target
    assert dimensions == expected, (q, dimensions, expected)
    return {
        "q": q,
        "s": s,
        "target_dimension": target,
        "minimal_tail_width": len(dimensions),
        "dimensions": dimensions,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("q", nargs="*", type=int, default=[1, 2, 3])
    parser.add_argument("--prime", type=int, default=1000003)
    args = parser.parse_args()
    for q in args.q:
        print(profile(q, args.prime), flush=True)

