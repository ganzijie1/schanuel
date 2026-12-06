#!/usr/bin/env python3
"""Audit the closed rational source pivots for the base terminal packet."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "terminal", HERE / "check-base-terminal-kernel-profile-modp.py")
assert SPEC is not None and SPEC.loader is not None
TERMINAL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TERMINAL)
VS = TERMINAL.VS


def pivot_columns(a):
    reduced, rank = a.rref()
    return [next(j for j in range(reduced.ncols()) if reduced[i, j])
            for i in range(rank)]


def expected_pivots(q):
    s = q + 1
    b = s * s + 3 * s + 1
    answer = set()
    # Deepest lower arm L_s=(a,r)=(s,s).
    answer.update((u, s, s, 0)
                  for u in range(s * s - 1, s * s + 2 * s + 1))
    # The next lower arm, with one U_s replacement at the penultimate source.
    for u in range(s * s + 3, s * s + 2 * s + 1):
        if u == s * s + 2 * s - 1:
            answer.add((u, s + 1, s, 0))
        else:
            answer.add((u, s + 1, s - 1, 0))
    # Final two rational-spine flags.
    answer.update((u, a, 0, 0)
                  for u in (b - 2, b - 1)
                  for a in range(2, 2 * s))
    assert len(answer) == 8 * q + 4
    return answer


def expected_matching(q):
    """Closed source-to-target matching suggested by the terminal support."""
    s = q + 1
    b = s * s + 3 * s + 1
    q0, q1 = b - 2, b - 1
    a0, aend = s * s - 1, s * s + 2 * s
    matching = {}

    # The two spine flags occupy the low deficits on their own fibres.
    for a in range(2, 2 * s):
        matching[(b - 2, a, 0, 0)] = (q0, a)
        matching[(b - 1, a, 0, 0)] = (q1, a)

    # The next arm occupies the middle part of the first fibre.
    for u in range(s * s + 3, aend + 1):
        source = ((u, s + 1, s, 0) if u == aend - 1
                  else (u, s + 1, s - 1, 0))
        matching[source] = (q0, s * s + 4 * s - u)

    # The deepest lower arm closes the two high rows of the first fibre
    # and then the entire high part of the second fibre.
    matching[(a0, s, s, 0)] = (q0, 4 * s - 1)
    matching[(a0 + 1, s, s, 0)] = (q0, 4 * s - 2)
    matching[(a0 + 2, s, s, 0)] = (q1, 4 * s - 1)
    for u in range(a0 + 3, aend):
        matching[(u, s, s, 0)] = (q1, s * s + 4 * s - u)
    matching[(aend, s, s, 0)] = (q1, 2 * s)

    target = {(qq, d) for qq in (q0, q1) for d in range(2, 4 * s)}
    assert set(matching) == expected_pivots(q)
    assert set(matching.values()) == target
    assert len(set(matching.values())) == len(matching)
    return matching


def expected_nontrivial_components(q):
    s = q + 1
    aend = s * s + 2 * s
    answer = set()
    for u in range(s * s + 3, aend + 1):
        next_arm = ((u, s + 1, s, 0) if u == aend - 1
                    else (u, s + 1, s - 1, 0))
        answer.add(frozenset((next_arm, (u - 1, s, s, 0))))
    assert len(answer) == 2 * s - 2
    return answer


def terminal_schur_data(q, prime):
    """Return the source-normalized terminal Schur matrix and its labels."""
    s = q + 1
    width = 3 * q + 5
    b, _chart, labels, rows, matrix = VS.MODP.modular_matrix(s, prime)
    previous_indices = [i for i, label in enumerate(labels)
                        if label[3] == 0 and label[0] >= b - width]
    current_indices = [i for i, label in enumerate(labels)
                       if label[3] == 1 and label[0] >= b - width]
    previous = VS.select_cols(matrix, previous_indices, prime)
    current = VS.select_cols(matrix, current_indices, prime)
    relation = VS.hstack(previous, VS.neg(current, prime), prime)
    relation_kernel = relation.nullspace()[0]
    projection = nmod_mat(len(previous_indices), relation.ncols(), prime)
    for i in range(len(previous_indices)):
        projection[i, i] = 1
    common = previous * projection * relation_kernel
    low_indices = [i for i, row in enumerate(rows) if row[0] < b - 2]
    terminal_parameters = (
        VS.select_rows(common, low_indices, prime).nullspace()[0])
    section = relation_kernel * terminal_parameters
    output = common * terminal_parameters

    output_basis_columns = pivot_columns(output)
    section_basis = VS.select_cols(section, output_basis_columns, prime)
    output_basis = VS.select_cols(output, output_basis_columns, prime)
    source_pivot_rows = pivot_columns(section_basis.transpose())
    pivot_block = VS.select_rows(section_basis, source_pivot_rows, prime)
    normalized_output = output_basis * pivot_block.inv()
    joined_labels = ([labels[i] for i in previous_indices]
                     + [labels[i] for i in current_indices])
    source_labels = [joined_labels[i] for i in source_pivot_rows]
    target_set = set(expected_matching(q).values())
    target_indices = [i for i, row in enumerate(rows) if row in target_set]
    target_labels = [rows[i] for i in target_indices]
    terminal = VS.select_rows(normalized_output, target_indices, prime)
    return b, source_labels, target_labels, terminal


def topological_order(vertex_count, edges):
    successors = [set() for _ in range(vertex_count)]
    indegree = [0] * vertex_count
    for left, right in edges:
        if left == right or right in successors[left]:
            continue
        successors[left].add(right)
        indegree[right] += 1
    ready = [i for i, degree in enumerate(indegree) if degree == 0]
    answer = []
    while ready:
        vertex = ready.pop()
        answer.append(vertex)
        for right in successors[vertex]:
            indegree[right] -= 1
            if indegree[right] == 0:
                ready.append(right)
    return answer if len(answer) == vertex_count else None


def strongly_connected_components(vertex_count, edges):
    successors = [set() for _ in range(vertex_count)]
    for left, right in edges:
        if left != right:
            successors[left].add(right)
    index = 0
    indices = [-1] * vertex_count
    lowlink = [0] * vertex_count
    stack = []
    on_stack = [False] * vertex_count
    components = []

    def visit(vertex):
        nonlocal index
        indices[vertex] = lowlink[vertex] = index
        index += 1
        stack.append(vertex)
        on_stack[vertex] = True
        for right in successors[vertex]:
            if indices[right] == -1:
                visit(right)
                lowlink[vertex] = min(lowlink[vertex], lowlink[right])
            elif on_stack[right]:
                lowlink[vertex] = min(lowlink[vertex], indices[right])
        if lowlink[vertex] == indices[vertex]:
            component = []
            while True:
                right = stack.pop()
                on_stack[right] = False
                component.append(right)
                if right == vertex:
                    break
            components.append(component)

    for vertex in range(vertex_count):
        if indices[vertex] == -1:
            visit(vertex)
    return components


def audit_matching(q, prime):
    _b, source_labels, target_labels, terminal = terminal_schur_data(q, prime)
    matching = expected_matching(q)
    source_position = {label: i for i, label in enumerate(source_labels)}
    target_position = {label: i for i, label in enumerate(target_labels)}
    inverse_matching = {target: source for source, target in matching.items()}
    diagonal = {source: int(terminal[target_position[target],
                                     source_position[source]])
                for source, target in matching.items()}

    # A nonzero in the row matched to i and the column j imposes i <= j
    # for a simultaneous row/column ordering making the matrix upper triangular.
    ordered_sources = list(source_labels)
    vertex = {source: i for i, source in enumerate(ordered_sources)}
    edges = []
    support_size = 0
    for row_index, target in enumerate(target_labels):
        row_source = inverse_matching[target]
        for column_index, column_source in enumerate(source_labels):
            if terminal[row_index, column_index]:
                support_size += 1
                edges.append((vertex[row_source], vertex[column_source]))
    order = topological_order(len(ordered_sources), edges)
    components = strongly_connected_components(len(ordered_sources), edges)
    block_data = []
    for component in components:
        component_sources = [ordered_sources[i] for i in component]
        row_indices = [target_position[matching[source]]
                       for source in component_sources]
        column_indices = [source_position[source]
                          for source in component_sources]
        block = nmod_mat(len(component), len(component), prime)
        for i, row_index in enumerate(row_indices):
            for j, column_index in enumerate(column_indices):
                block[i, j] = terminal[row_index, column_index]
        block_data.append({
            "size": len(component),
            "determinant": int(block.det()),
            "sources": component_sources,
        })
    actual_nontrivial = {
        frozenset(data["sources"])
        for data in block_data if data["size"] > 1
    }
    expected_nontrivial = expected_nontrivial_components(q)
    return {
        "q": q,
        "size": len(source_labels),
        "support_size": support_size,
        "expected_support_size": 14 * (q + 1) - 7,
        "all_matched_entries_nonzero": all(diagonal.values()),
        "support_is_acyclic": order is not None,
        "block_sizes": sorted(len(component) for component in components),
        "block_determinants": sorted(data["determinant"]
                                     for data in block_data
                                     if data["size"] > 1),
        "nontrivial_blocks": [data for data in block_data
                              if data["size"] > 1],
        "closed_block_formula_holds":
            actual_nontrivial == expected_nontrivial,
        "determinant": int(terminal.det()),
        "matched_values": [diagonal[source] for source in ordered_sources],
    }


def audit(q, prime):
    s, v = q + 1, 1
    width = 3 * q + 5
    b, _chart, labels, rows, matrix = VS.MODP.modular_matrix(s, prime)
    previous_indices = [i for i, label in enumerate(labels)
                        if label[3] == 0 and label[0] >= b - width]
    current_indices = [i for i, label in enumerate(labels)
                       if label[3] == 1 and label[0] >= b - width]
    previous = VS.select_cols(matrix, previous_indices, prime)
    current = VS.select_cols(matrix, current_indices, prime)
    relation = VS.hstack(previous, VS.neg(current, prime), prime)
    relation_kernel = relation.nullspace()[0]
    projection = nmod_mat(len(previous_indices), relation.ncols(), prime)
    for i in range(len(previous_indices)):
        projection[i, i] = 1
    common = previous * projection * relation_kernel
    low_indices = [i for i, row in enumerate(rows) if row[0] < b - 2]
    terminal_parameters = (
        VS.select_rows(common, low_indices, prime).nullspace()[0])
    section = relation_kernel * terminal_parameters
    output = common * terminal_parameters

    output_basis_columns = pivot_columns(output)
    section_basis = VS.select_cols(section, output_basis_columns, prime)
    source_pivot_rows = pivot_columns(section_basis.transpose())
    joined_labels = ([labels[i] for i in previous_indices]
                     + [labels[i] for i in current_indices])
    actual = {joined_labels[i] for i in source_pivot_rows}
    expected = expected_pivots(q)
    return {
        "q": q,
        "s": s,
        "terminal_rank": output.rank(),
        "source_pivot_count": len(actual),
        "closed_formula_holds": actual == expected,
        "only_actual": sorted(actual - expected),
        "only_expected": sorted(expected - actual),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("q", nargs="*", type=int, default=[1, 2, 3])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for q in args.q:
        result = audit(q, args.prime)
        print(result, flush=True)
        assert result["closed_formula_holds"]
        matching_result = audit_matching(q, args.prime)
        print(matching_result, flush=True)
        assert matching_result["all_matched_entries_nonzero"]
        assert (matching_result["support_size"]
                == matching_result["expected_support_size"])
        assert matching_result["closed_block_formula_holds"]
        assert all(value for value in matching_result["block_determinants"])
