#!/usr/bin/env python3
"""Minimal counterexample to the naive excess-one flag lifting."""

from __future__ import annotations

import importlib.util
from fractions import Fraction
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
FLAGS = load("flag_connection", "check-d2-cokernel-flag-connection.py")


def submatrix(matrix, indices):
    answer = fmpq_mat(matrix.nrows(), len(indices))
    for row in range(matrix.nrows()):
        for j, old_j in enumerate(indices):
            answer[row, j] = matrix[row, old_j]
    return answer


def audit_page_one():
    B, _chart, labels, _rows, matrix = MIXED.exact_matrix(1)
    by_v = {v: [i for i, label in enumerate(labels) if label[3] == v]
            for v in (0, 1)}
    A0 = submatrix(matrix, by_v[0])
    A1 = submatrix(matrix, by_v[1])
    joined = fmpq_mat(matrix.nrows(), A0.ncols() + A1.ncols())
    for row in range(matrix.nrows()):
        for j in range(A0.ncols()):
            joined[row, j] = A0[row, j]
        for j in range(A1.ncols()):
            joined[row, A0.ncols() + j] = A1[row, j]
    intersection_dimension = A0.rank() + A1.rank() - joined.rank()
    assert intersection_dimension == 4

    # Every positive excess of the scalar v=0 block is identically zero.
    v0_kinds = sorted({label[1:] for label in labels if label[3] == 0})
    for kind in v0_kinds:
        for excess in range(1, 5):
            for d in range(2, 16):
                assert FLAGS.excess_entry(kind, d, excess) == 0

    # The v=1 projections of the four explicit mixed relations have four
    # independent images.  Those images are the actual leading overlap.
    image_columns = []
    for generator in MIXED.S1_MIXED:
        local = fmpq_mat(len(by_v[1]), 1)
        for j, source_index in enumerate(by_v[1]):
            local[j, 0] = generator.get(labels[source_index], 0)
        image_columns.append(A1 * local)
        full = fmpq_mat(len(labels), 1)
        for label, value in generator.items():
            full[labels.index(label), 0] = value
        assert matrix * full == fmpq_mat(matrix.nrows(), 1)
    images = fmpq_mat(matrix.nrows(), 4)
    for j, column in enumerate(image_columns):
        for row in range(matrix.nrows()):
            images[row, j] = column[row, 0]
    assert images.rank() == 4

    print({
        "s": 1,
        "naive_positive_excess_rank": 0,
        "required_board_rank": 4,
        "leading_image_intersection_dimension": intersection_dimension,
        "explicit_overlap_image_rank": images.rank(),
        "B": B,
    })


def audit_first_excess_recurrence():
    # Gamma^(1)(d,m)=(v/2) Gamma^(0)(d-2,m-1), with the radial
    # support m=d-a-v-j included explicitly.
    for s in (1, 2, 3):
        for kind in MIXED.active_chart(s):
            a, _r, v = kind
            if v == 0:
                continue
            for d in range(4, 30):
                m = d - a - v - 1
                left = FLAGS.exact_entry_by_excess(kind, d, m)
                right = Fraction(v, 2) * FLAGS.exact_entry_by_excess(
                    kind, d - 2, m - 1)
                assert left == right, (s, kind, d, m, left, right)
    print("first-excess recurrence verified exactly for s<=3")


def audit_page_two_intersections():
    _B, _chart, labels, _rows, matrix = MIXED.exact_matrix(2)
    dimensions = []
    for v in (1, 2):
        earlier = [i for i, label in enumerate(labels) if label[3] < v]
        current = [i for i, label in enumerate(labels) if label[3] == v]
        A_earlier = submatrix(matrix, earlier)
        A_current = submatrix(matrix, current)
        dimensions.append(
            A_earlier.rank() + A_current.rank() - matrix.rank()
            if len(earlier) + len(current) == matrix.ncols()
            else A_earlier.rank() + A_current.rank()
            - submatrix(matrix, earlier + current).rank())
    assert dimensions == [24, 12]
    print({"s": 2, "successive_leading_image_intersections": dimensions})


if __name__ == "__main__":
    audit_page_one()
    audit_page_two_intersections()
    audit_first_excess_recurrence()
    print("PASS over Q: minimal counterexample and corrected recurrence")
