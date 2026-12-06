#!/usr/bin/env python3
"""Construct corrected finite packet lifts by local obstruction killing.

This does not use the global formula for dim(im A_<v intersect im A_v).
At stage k it restricts the exact common-image equation to the new
Ferrers block E_k.  The cokernel of that restriction is the precise local
obstruction.  A pivot-column right inverse gives explicit source lifts;
the kernel is carried to the next stage.
"""

from __future__ import annotations

import argparse
import importlib.util
from math import comb
from pathlib import Path

from flint import fmpq_mat


HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


MIXED = load("mixed_signatures", "check-d2-mixed-popov-signatures.py")
QUOTIENT = load("quotient_map", "check-d2-mixed-board-quotient-map.py")


def select_columns(matrix, indices):
    answer = fmpq_mat(matrix.nrows(), len(indices))
    for i in range(matrix.nrows()):
        for j, old_j in enumerate(indices):
            answer[i, j] = matrix[i, old_j]
    return answer


def select_rows(matrix, indices):
    answer = fmpq_mat(len(indices), matrix.ncols())
    for i, old_i in enumerate(indices):
        for j in range(matrix.ncols()):
            answer[i, j] = matrix[old_i, j]
    return answer


def hstack(left, right):
    answer = fmpq_mat(left.nrows(), left.ncols() + right.ncols())
    for i in range(answer.nrows()):
        for j in range(left.ncols()):
            answer[i, j] = left[i, j]
        for j in range(right.ncols()):
            answer[i, left.ncols() + j] = right[i, j]
    return answer


def negate(matrix):
    answer = fmpq_mat(matrix.nrows(), matrix.ncols())
    for i in range(matrix.nrows()):
        for j in range(matrix.ncols()):
            answer[i, j] = -matrix[i, j]
    return answer


def columns(vectors, nrows):
    answer = fmpq_mat(nrows, len(vectors))
    for j, vector in enumerate(vectors):
        for i in range(nrows):
            answer[i, j] = vector[i, 0]
    return answer


def kernel_matrix(matrix):
    return columns(QUOTIENT.ordered_kernel(matrix), matrix.ncols())


def ferrers_stages(s, v, B):
    q = s - v
    groups = s * (s + 1) // 2 - comb(q, 2)
    height = 2 * q + 1
    return [[(B - 2 * groups + 2 * (k - 1) + epsilon,
              2 * v + deficit)
             for epsilon in (0, 1)
             for deficit in range(2 * min(k, height))]
            for k in range(1, groups + 1)]


def local_sections(s, v):
    B, _chart, labels, rows, exact = MIXED.exact_matrix(s)
    previous_indices = [i for i, label in enumerate(labels) if label[3] < v]
    current_indices = [i for i, label in enumerate(labels) if label[3] == v]
    previous = select_columns(exact, previous_indices)
    current = select_columns(exact, current_indices)

    # A_<v x_<v = A_v x_v.
    relation = hstack(previous, negate(current))
    surviving = kernel_matrix(relation)
    projection = fmpq_mat(len(previous_indices), relation.ncols())
    for i in range(len(previous_indices)):
        projection[i, i] = 1
    common_image = previous * projection

    reports = []
    all_sections = []
    earlier_rows = []
    for k, stage in enumerate(ferrers_stages(s, v, B), start=1):
        stage_indices = [rows.index(row) for row in stage]
        beta = select_rows(common_image * surviving, stage_indices)
        reduced, rank = beta.rref()
        obstruction = beta.nrows() - rank
        assert obstruction == 0, (s, v, k, obstruction)

        # Pivot columns make a square invertible restriction.  Multiplying
        # by its inverse is an explicit right inverse beta * section = I.
        pivots = QUOTIENT.pivot_columns(reduced, rank)
        pivot_block = select_columns(beta, pivots)
        section = select_columns(surviving, pivots) * pivot_block.inv()
        identity = pivot_block * pivot_block.inv()
        expected_identity = fmpq_mat(beta.nrows(), beta.nrows())
        for i in range(beta.nrows()):
            expected_identity[i, i] = 1
        assert identity == expected_identity

        image = common_image * section
        if earlier_rows:
            assert select_rows(image, earlier_rows) == fmpq_mat(
                len(earlier_rows), image.ncols())
        stage_identity = fmpq_mat(len(stage), len(stage))
        for i in range(len(stage)):
            stage_identity[i, i] = 1
        assert select_rows(image, stage_indices) == stage_identity
        assert relation * section == fmpq_mat(relation.nrows(), section.ncols())
        all_sections.append(section)

        radial_support = []
        joined_labels = ([labels[i] for i in previous_indices]
                         + [labels[i] for i in current_indices])
        for j in range(section.ncols()):
            us = {joined_labels[i][0] for i in range(section.nrows())
                  if section[i, j]}
            radial_support.append((min(us), max(us), len(us)))
        reports.append({
            "k": k,
            "rows": len(stage),
            "obstruction_cokernel": obstruction,
            "pivot_minor_det": str(pivot_block.det()),
            "right_inverse_columns": pivots,
            "source_radial_support": radial_support,
        })

        # The unresolved directions, including pure kernels, are exactly
        # ker(beta); they are the correction space available at stage k+1.
        surviving = surviving * kernel_matrix(beta)
        earlier_rows.extend(stage_indices)

    # Direct certificate checks, independent of any intersection dimension.
    total = sum(len(stage) for stage in ferrers_stages(s, v, B))
    assert sum(section.ncols() for section in all_sections) == total
    return {
        "s": s,
        "v": v,
        "finite_relation_shape": (relation.nrows(), relation.ncols()),
        "stages": reports,
        "constructed_lifts": total,
        "method": "successive exact right inverses of beta_k; no global dim W input",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pairs", nargs="*", default=["1:1", "2:1", "2:2"])
    args = parser.parse_args()
    for pair in args.pairs:
        s, v = map(int, pair.split(":"))
        print(local_sections(s, v))
    print("PASS over Q: corrected packet lifts by local obstruction killing")
