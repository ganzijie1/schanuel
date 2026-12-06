#!/usr/bin/env python3
"""Exact leading-image intersections and concrete overlap minors."""

from __future__ import annotations

import argparse
import importlib.util
from collections import Counter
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
FLAGS = load("flag_connection", "check-d2-cokernel-flag-connection.py")
QUOTIENT = load("quotient_map", "check-d2-mixed-board-quotient-map.py")


def select_columns(matrix, indices):
    answer = fmpq_mat(matrix.nrows(), len(indices))
    for row in range(matrix.nrows()):
        for j, old_j in enumerate(indices):
            answer[row, j] = matrix[row, old_j]
    return answer


def select_rows(matrix, indices):
    answer = fmpq_mat(len(indices), matrix.ncols())
    for i, old_i in enumerate(indices):
        for column in range(matrix.ncols()):
            answer[i, column] = matrix[old_i, column]
    return answer


def negate(matrix):
    answer = fmpq_mat(matrix.nrows(), matrix.ncols())
    for i in range(matrix.nrows()):
        for j in range(matrix.ncols()):
            answer[i, j] = -matrix[i, j]
    return answer


def leading_matrix(s: int):
    B, chart, labels, rows, _exact = MIXED.exact_matrix(s)
    matrix = fmpq_mat(len(rows), len(labels))
    for i, (output_q, d) in enumerate(rows):
        for j, (u, a, r, v) in enumerate(labels):
            radial = output_q - u
            if radial == d - a - v:
                matrix[i, j] = str(FLAGS.excess_entry((a, r, v), d, 0))
    return B, chart, labels, rows, matrix


def column_basis(matrix):
    reduced, rank = matrix.rref()
    pivots = QUOTIENT.pivot_columns(reduced, rank)
    return select_columns(matrix, pivots), pivots


def hstack(left, right):
    result = fmpq_mat(left.nrows(), left.ncols() + right.ncols())
    for i in range(result.nrows()):
        for j in range(left.ncols()):
            result[i, j] = left[i, j]
        for j in range(right.ncols()):
            result[i, left.ncols() + j] = right[i, j]
    return result


def overlap_minor(previous, current):
    U, previous_pivots = column_basis(previous)
    V, current_pivots = column_basis(current)
    relation = hstack(U, negate(V))
    kernel = QUOTIENT.ordered_kernel(relation)
    intersection_dimension = len(kernel)
    coordinates = fmpq_mat(U.ncols(), intersection_dimension)
    for j, vector in enumerate(kernel):
        for i in range(U.ncols()):
            coordinates[i, j] = vector[i, 0]
    images = U * coordinates
    assert images.rank() == intersection_dimension

    # Pivot columns of images^T are independent rows of images.
    reduced_t, rank_t = images.transpose().rref()
    pivot_rows = QUOTIENT.pivot_columns(reduced_t, rank_t)
    minor = select_rows(images, pivot_rows)
    assert minor.nrows() == minor.ncols() == intersection_dimension
    determinant = minor.det()
    assert determinant
    return {
        "dimension": intersection_dimension,
        "previous_column_pivots": previous_pivots,
        "current_column_pivots": current_pivots,
        "pivot_rows": pivot_rows,
        "determinant": determinant,
        "images": images,
    }


def audit(s: int):
    B, _chart, labels, rows, exact = MIXED.exact_matrix(s)
    _B2, _chart2, _labels2, _rows2, leading = leading_matrix(s)
    mode_reports = {}
    for mode, operator in (("raw_Hermite_leading", leading),
                           ("full_filtered_operator", exact)):
        reports = []
        for v in range(1, s + 1):
            earlier_indices = [i for i, label in enumerate(labels) if label[3] < v]
            current_indices = [i for i, label in enumerate(labels) if label[3] == v]
            previous = select_columns(operator, earlier_indices)
            current = select_columns(operator, current_indices)
            result = overlap_minor(previous, current)
            row_labels = [rows[i] for i in result["pivot_rows"]]
            q = s - v
            triangular_s = s * (s + 1) // 2
            groups = triangular_s - comb(q, 2)
            height = 2 * q + 1
            ferrers_rows = [
                (B - 2 * groups + 2 * (k - 1) + epsilon,
                 2 * v + j)
                for k in range(1, groups + 1)
                for epsilon in (0, 1)
                for j in range(2 * min(k, height))]
            ferrers_dimension = 4 * (2 * q + 1) * (
                triangular_s - q * (q + 1) // 2)
            if mode == "full_filtered_operator":
                assert row_labels == ferrers_rows, (s, v, row_labels, ferrers_rows)
                assert result["dimension"] == ferrers_dimension
            current_source_labels = [labels[current_indices[i]]
                                     for i in result["current_column_pivots"]]
            reports.append({
                "v": v,
                "q=s-v": s - v,
                "intersection_dimension": result["dimension"],
                "minor_det": str(result["determinant"]),
                "ferrers_rows_match": row_labels == ferrers_rows,
                "ferrers_dimension_formula": ferrers_dimension,
                "pivot_row_q_counts": dict(sorted(Counter(q for q, _d in row_labels).items())),
                "pivot_row_d_counts": dict(sorted(Counter(d for _q, d in row_labels).items())),
                "current_basis_source_type_counts": dict(sorted(
                    Counter((a, r) for _u, a, r, _v in current_source_labels).items())),
            })
        mode_reports[mode] = reports
    print({"s": s, "B": B, "overlap_layers": mode_reports})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2])
    args = parser.parse_args()
    for page in args.pages:
        audit(page)
    print("PASS over Q: concrete leading-overlap minors")
