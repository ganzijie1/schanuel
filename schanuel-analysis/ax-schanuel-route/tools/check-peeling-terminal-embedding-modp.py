#!/usr/bin/env python3
"""Test the canonical terminal embedding behind Hermite peeling.

The embedded smaller relation is shifted by B_s-B_(s-1) in source and by
one in Hermite level.  This checker asks whether its low trace is exactly
the full larger low trace after 2s guard fibres.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "vs", HERE / "check-vs-local-beta-modp.py")
assert SPEC is not None and SPEC.loader is not None
VS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VS)


def vstack(a, b, prime):
    assert a.ncols() == b.ncols()
    out = nmod_mat(a.nrows() + b.nrows(), a.ncols(), prime)
    for i in range(a.nrows()):
        for j in range(a.ncols()):
            out[i, j] = a[i, j]
    for i in range(b.nrows()):
        for j in range(b.ncols()):
            out[a.nrows() + i, j] = b[i, j]
    return out


def independent_columns(a):
    reduced, rank = a.rref()
    pivots = []
    for i in range(rank):
        pivots.append(next(j for j in range(reduced.ncols())
                           if reduced[i, j]))
    return pivots


def solve_full_column_rank(a, b, prime):
    """Solve a*x=b when a has full column rank and b is in its image."""
    assert a.nrows() == b.nrows()
    row_indices = independent_columns(a.transpose())
    assert len(row_indices) == a.ncols()
    square = nmod_mat(a.ncols(), a.ncols(), prime)
    rhs = nmod_mat(a.ncols(), b.ncols(), prime)
    for i, old in enumerate(row_indices):
        for j in range(a.ncols()):
            square[i, j] = a[old, j]
        for j in range(b.ncols()):
            rhs[i, j] = b[old, j]
    answer = square.inv() * rhs
    assert a * answer == b
    return answer


def relation_data(s, v, guard, prime):
    b, _chart, labels, rows, matrix = VS.MODP.modular_matrix(s, prime)
    previous_indices = [i for i, label in enumerate(labels) if label[3] < v]
    current_indices = [i for i, label in enumerate(labels) if label[3] == v]
    previous = VS.select_cols(matrix, previous_indices, prime)
    current = VS.select_cols(matrix, current_indices, prime)
    q = s - v
    first_saturated = 2 * s + 1 + q * q + 3 * q
    window_indices = [i for i, row in enumerate(rows)
                      if row[0] < first_saturated + guard]
    low_indices = [i for i, row in enumerate(rows)
                   if row[0] < first_saturated]
    relation = VS.hstack(
        VS.select_rows(previous, window_indices, prime),
        VS.neg(VS.select_rows(current, window_indices, prime), prime),
        prime,
    )
    kernel = relation.nullspace()[0]
    projection = nmod_mat(len(previous_indices), relation.ncols(), prime)
    for i in range(len(previous_indices)):
        projection[i, i] = 1
    low_map = VS.select_rows(previous, low_indices, prime) * projection
    joined_labels = ([labels[i] for i in previous_indices]
                     + [labels[i] for i in current_indices])
    return {
        "b": b,
        "q": q,
        "relation": relation,
        "kernel": kernel,
        "low_map": low_map,
        "joined_labels": joined_labels,
        "low_row_labels": [rows[i] for i in low_indices],
    }


def audit(s, v, g, prime):
    assert v >= 2
    q = s - v
    small = relation_data(s - 1, v - 1, g, prime)
    large = relation_data(s, v, 2 * s + g, prime)
    assert small["q"] == q == large["q"]
    delta = large["b"] - small["b"]
    assert delta == 2 * s + 2

    large_index = {label: i for i, label in enumerate(large["joined_labels"])}

    def embedding_at(source_shift):
        embedding = nmod_mat(len(large["joined_labels"]),
                             len(small["joined_labels"]), prime)
        targets = []
        for j, (u, a, r, level) in enumerate(small["joined_labels"]):
            target = (u + source_shift, a, r, level + 1)
            assert target in large_index, (s, v, target)
            target_index = large_index[target]
            targets.append(target_index)
            embedding[target_index, j] = 1
        return embedding, targets

    terminal_embedding, _terminal_targets = embedding_at(delta)
    terminal_kernel = terminal_embedding * small["kernel"]
    terminal_relation_defect = (large["relation"] * terminal_kernel).rank()
    terminal_trace_rank = (large["low_map"] * terminal_kernel).rank()

    head_embedding, head_targets = embedding_at(0)
    raw_head_kernel = head_embedding * small["kernel"]
    raw_defect = large["relation"] * raw_head_kernel
    complement_indices = [i for i in range(len(large["joined_labels"]))
                          if i not in set(head_targets)]
    complement_relation = VS.select_cols(
        large["relation"], complement_indices, prime)
    complement_basis_indices = independent_columns(complement_relation)
    complement_basis = VS.select_cols(
        complement_relation, complement_basis_indices, prime)
    augmented_rank = VS.hstack(complement_basis, raw_defect, prime).rank()
    correction_solvable = augmented_rank == complement_basis.rank()
    corrected_kernel = None
    corrected_relation_defect = None
    corrected_trace_rank = None
    corrected_joined_column_rank = None
    trace_images_equal = False
    if correction_solvable:
        coefficients = solve_full_column_rank(
            complement_basis, VS.neg(raw_defect, prime), prime)
        correction_coordinates = nmod_mat(
            len(large["joined_labels"]), complement_basis.ncols(), prime)
        for j, basis_index in enumerate(complement_basis_indices):
            correction_coordinates[complement_indices[basis_index], j] = 1
        corrected_kernel = (raw_head_kernel
                            + correction_coordinates * coefficients)
        corrected_relation_defect = (
            large["relation"] * corrected_kernel).rank()

    full_trace = large["low_map"] * large["kernel"]
    full_rank = full_trace.rank()
    if corrected_kernel is not None:
        corrected_trace = large["low_map"] * corrected_kernel
        corrected_trace_rank = corrected_trace.rank()
        corrected_joined_column_rank = vstack(
            full_trace.transpose(), corrected_trace.transpose(), prime).rank()
        trace_images_equal = (corrected_trace_rank == full_rank
                              == corrected_joined_column_rank)
    small_trace = small["low_map"] * small["kernel"]
    small_pivots = independent_columns(small_trace.transpose())
    large_pivots = independent_columns(full_trace.transpose())
    small_pivot_labels = [small["low_row_labels"][i] for i in small_pivots]
    large_pivot_labels = [large["low_row_labels"][i] for i in large_pivots]
    shifted_small_pivots = [(radial + 2, deficit + 2)
                            for radial, deficit in small_pivot_labels]
    pivot_shift_holds = shifted_small_pivots == large_pivot_labels
    return {
        "larger": (s, v),
        "smaller": (s - 1, v - 1),
        "q": q,
        "g": g,
        "source_shift": delta,
        "terminal_relation_defect": terminal_relation_defect,
        "terminal_low_trace_rank": terminal_trace_rank,
        "raw_head_relation_defect": raw_defect.rank(),
        "complement_relation_rank": complement_basis.rank(),
        "correction_solvable": correction_solvable,
        "corrected_relation_defect": corrected_relation_defect,
        "full_low_trace_rank": full_rank,
        "corrected_low_trace_rank": corrected_trace_rank,
        "corrected_joined_column_rank": corrected_joined_column_rank,
        "trace_images_equal": trace_images_equal,
        "small_pivot_labels": small_pivot_labels,
        "large_pivot_labels": large_pivot_labels,
        "pivot_shift_holds": pivot_shift_holds,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("triples", nargs="*", default=["3:2:0"])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for triple in args.triples:
        s, v, g = map(int, triple.split(":"))
        result = audit(s, v, g, args.prime)
        print(result, flush=True)
        assert result["terminal_relation_defect"] == 0
        assert result["pivot_shift_holds"]
