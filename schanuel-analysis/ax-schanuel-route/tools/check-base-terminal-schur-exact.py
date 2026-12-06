#!/usr/bin/env python3
"""Exact-Q audit of the base terminal Schur blocks.

Only the terminal source tail is materialised.  Columns in that tail vanish
below its first radial index, so this is exactly the same kernel calculation
as the full matrix but is much smaller.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import fmpq_mat


HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


MIXED = load("mixed_exact", "check-d2-mixed-popov-signatures.py")
COEFF = MIXED.COEFFICIENTS
SOURCE = load("terminal_source", "check-base-terminal-source-pivots.py")


def select_rows(matrix, indices):
    return fmpq_mat([[matrix[i, j] for j in range(matrix.ncols())]
                     for i in indices])


def select_cols(matrix, indices):
    return fmpq_mat([[matrix[i, j] for j in indices]
                     for i in range(matrix.nrows())])


def hstack(left, right):
    return fmpq_mat([[left[i, j] for j in range(left.ncols())]
                     + [right[i, j] for j in range(right.ncols())]
                     for i in range(left.nrows())])


def pivot_columns(matrix):
    reduced, rank = matrix.rref()
    return [next(j for j in range(reduced.ncols()) if reduced[i, j])
            for i in range(rank)]


def nullspace(matrix):
    reduced, rank = matrix.rref()
    pivots = [next(j for j in range(reduced.ncols()) if reduced[i, j])
              for i in range(rank)]
    pivot_set = set(pivots)
    free = [j for j in range(matrix.ncols()) if j not in pivot_set]
    answer = fmpq_mat(matrix.ncols(), len(free))
    for column, free_column in enumerate(free):
        answer[free_column, column] = 1
        for row, pivot in enumerate(pivots):
            answer[pivot, column] = -reduced[row, free_column]
    assert matrix * answer == fmpq_mat(matrix.nrows(), len(free))
    return answer


def exact_tail_matrix(q):
    s = q + 1
    b = s * s + 3 * s + 1
    width = 3 * q + 5
    chart = MIXED.active_chart(s)
    labels = [(u,) + kind
              for u in range(b - width, b)
              for kind in chart]
    rows = [(radial, deficit)
            for radial in range(b - width, b)
            for deficit in range(2, len(chart) + 2)]
    matrix = fmpq_mat(len(rows), len(labels))
    for i, (radial, deficit) in enumerate(rows):
        for j, (u, a, r, v) in enumerate(labels):
            matrix[i, j] = str(COEFF.coefficient(
                (a, r, v), deficit, radial - u))
    return b, labels, rows, matrix


def exact_terminal_schur(q):
    b, labels, rows, matrix = exact_tail_matrix(q)
    previous_indices = [i for i, label in enumerate(labels)
                        if label[3] == 0]
    current_indices = [i for i, label in enumerate(labels)
                       if label[3] == 1]
    previous = select_cols(matrix, previous_indices)
    current = select_cols(matrix, current_indices)
    relation = hstack(previous, current * (-1))
    relation_kernel = nullspace(relation)
    projection = fmpq_mat(len(previous_indices), relation.ncols())
    for i in range(len(previous_indices)):
        projection[i, i] = 1
    common = previous * projection * relation_kernel
    low_indices = [i for i, row in enumerate(rows) if row[0] < b - 2]
    terminal_parameters = nullspace(select_rows(common, low_indices))
    section = relation_kernel * terminal_parameters
    output = common * terminal_parameters

    output_basis_columns = pivot_columns(output)
    section_basis = select_cols(section, output_basis_columns)
    output_basis = select_cols(output, output_basis_columns)
    source_pivot_rows = pivot_columns(section_basis.transpose())
    pivot_block = select_rows(section_basis, source_pivot_rows)
    pivot_inverse = pivot_block.inv()
    normalized_output = output_basis * pivot_inverse
    normalized_section = section_basis * pivot_inverse
    joined_labels = ([labels[i] for i in previous_indices]
                     + [labels[i] for i in current_indices])
    source_labels = [joined_labels[i] for i in source_pivot_rows]
    target_set = set(SOURCE.expected_matching(q).values())
    target_indices = [i for i, row in enumerate(rows) if row in target_set]
    target_labels = [rows[i] for i in target_indices]
    terminal = select_rows(normalized_output, target_indices)
    assert set(source_labels) == SOURCE.expected_pivots(q)
    assert set(target_labels) == target_set
    return (source_labels, target_labels, terminal,
            joined_labels, normalized_section)


def audit(q):
    (source_labels, target_labels, terminal,
     joined_labels, normalized_section) = exact_terminal_schur(q)
    matching = SOURCE.expected_matching(q)
    source_position = {label: i for i, label in enumerate(source_labels)}
    target_position = {label: i for i, label in enumerate(target_labels)}
    inverse_matching = {target: source for source, target in matching.items()}
    edges = []
    for row_index, target in enumerate(target_labels):
        row_source = inverse_matching[target]
        for column_index, column_source in enumerate(source_labels):
            if terminal[row_index, column_index]:
                edges.append((source_position[row_source],
                              source_position[column_source]))
    components = SOURCE.strongly_connected_components(len(source_labels),
                                                       edges)
    blocks = []
    s = q + 1
    replacement_u = s * s + 2 * s - 1
    for component in components:
        if len(component) == 1:
            continue
        sources = [source_labels[i] for i in component]
        block = fmpq_mat([
            [terminal[target_position[matching[row_source]],
                      source_position[column_source]]
             for column_source in sources]
            for row_source in sources
        ])
        columns = [source_position[source] for source in sources]
        support_by_label = []
        for column in columns:
            support = {}
            for row, label in enumerate(joined_labels):
                if label[3] != 1 or not normalized_section[row, column]:
                    continue
                u, a, r, _v = label
                low_label = 2 * u - a + r - 2 * s
                support.setdefault(low_label, []).append(row)
            support_by_label.append(support)
        leading_label = min(support_by_label[0])
        assert leading_label == min(support_by_label[1])
        leading_rows = sorted(set(support_by_label[0][leading_label])
                              | set(support_by_label[1][leading_label]))
        ratio = next(normalized_section[row, columns[0]]
                     / normalized_section[row, columns[1]]
                     for row in leading_rows
                     if normalized_section[row, columns[1]])
        assert all(normalized_section[row, columns[0]]
                   == ratio * normalized_section[row, columns[1]]
                   for row in leading_rows)
        residual_labels = []
        for row, (u, a, r, v) in enumerate(joined_labels):
            residual = (normalized_section[row, columns[0]]
                        - ratio * normalized_section[row, columns[1]])
            if v == 1 and residual:
                residual_labels.append(2 * u - a + r - 2 * s)
        residual_label = min(residual_labels)
        block_u = max(source[0] for source in sources)
        assert leading_label == 2 * block_u - 2 * s - 4
        assert residual_label == leading_label + 2
        blocks.append({
            "distance_from_replacement": replacement_u - block_u,
            "sources": sources,
            "matrix": [[str(block[i, j]) for j in range(block.ncols())]
                       for i in range(block.nrows())],
            "determinant": str(block.det()),
            "collision_split": {
                "leading_label": leading_label,
                "residual_label": residual_label,
                "jump": residual_label - leading_label,
            },
        })
    return {
        "q": q,
        "size": terminal.nrows(),
        "determinant": str(terminal.det()),
        "nontrivial_blocks": blocks,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("q", nargs="*", type=int, default=[1, 2, 3])
    args = parser.parse_args()
    reports = [audit(value) for value in args.q]
    for report in reports:
        print(report, flush=True)
    by_q = {report["q"]: report for report in reports}
    for q, report in by_q.items():
        previous = by_q.get(q - 1)
        if previous is None:
            continue
        old = {block["distance_from_replacement"]: block["determinant"]
               for block in previous["nontrivial_blocks"]}
        new = {block["distance_from_replacement"]: block["determinant"]
               for block in report["nontrivial_blocks"]}
        for distance, determinant in old.items():
            # Convert through fmpq_mat so the comparison stays exact over Q.
            left = fmpq_mat([[new[distance]]])[0, 0]
            right = 4 * fmpq_mat([[determinant]])[0, 0]
            assert left == right, (q, distance, left, right)
        print({"q": q, "old_blocks_scale_by_four": True,
               "new_distances": sorted(set(new) - set(old))}, flush=True)
