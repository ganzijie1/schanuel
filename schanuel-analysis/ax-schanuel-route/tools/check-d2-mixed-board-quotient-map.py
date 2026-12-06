#!/usr/bin/env python3
"""Construct an actual finite mixed-board quotient map over Q.

This deliberately separates two statements:

* the flags of Note 1139 merely label a board of the right cardinality;
* the map below is an honest map to ker(T)/sum_v ker(T|_v), obtained by
  canonical ordered exact elimination of the finite Toeplitz matrix.

The latter is computational, rather than the still-missing closed all-s
Stirling/binomial lifting theorem.
"""

from __future__ import annotations

import argparse
import importlib.util
from collections import Counter
from pathlib import Path

from flint import fmpq, fmpq_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "mixed_signatures", HERE / "check-d2-mixed-popov-signatures.py")
assert SPEC is not None and SPEC.loader is not None
MIXED = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MIXED)
COEFFICIENTS = MIXED.COEFFICIENTS


def pivot_columns(reduced: fmpq_mat, rank: int) -> list[int]:
    answer = []
    previous = -1
    for row in range(rank):
        pivot = next(j for j in range(previous + 1, reduced.ncols())
                     if reduced[row, j])
        answer.append(pivot)
        previous = pivot
    return answer


def ordered_kernel(matrix: fmpq_mat, order=None) -> list[fmpq_mat]:
    """Free-column kernel basis in increasing source-column order."""
    if order is None:
        order = list(range(matrix.ncols()))
    permuted = fmpq_mat(matrix.nrows(), matrix.ncols())
    for row in range(matrix.nrows()):
        for j, old_j in enumerate(order):
            permuted[row, j] = matrix[row, old_j]
    reduced, rank = permuted.rref()
    pivots = pivot_columns(reduced, rank)
    pivot_set = set(pivots)
    free = [j for j in range(matrix.ncols()) if j not in pivot_set]
    vectors = []
    for f in free:
        permuted_vector = fmpq_mat(matrix.ncols(), 1)
        permuted_vector[f, 0] = 1
        for row, pivot in enumerate(pivots):
            permuted_vector[pivot, 0] = -reduced[row, f]
        vector = fmpq_mat(matrix.ncols(), 1)
        for j, old_j in enumerate(order):
            vector[old_j, 0] = permuted_vector[j, 0]
        vectors.append(vector)
    return vectors


def pure_basis(matrix: fmpq_mat, labels) -> list[fmpq_mat]:
    answer = []
    for v in sorted({label[3] for label in labels}):
        indices = [i for i, label in enumerate(labels) if label[3] == v]
        block = fmpq_mat(matrix.nrows(), len(indices))
        for row in range(matrix.nrows()):
            for j, source_index in enumerate(indices):
                block[row, j] = matrix[row, source_index]
        local_order = sorted(range(len(indices)), key=lambda j: (
            labels[indices[j]][0] - labels[indices[j]][1]
            - labels[indices[j]][3], indices[j]))
        for local in ordered_kernel(block, local_order):
            lifted = fmpq_mat(matrix.ncols(), 1)
            for i, source_index in enumerate(indices):
                lifted[source_index, 0] = local[i, 0]
            answer.append(lifted)
    return sorted(answer, key=lambda vector: vector_slope(vector, labels))


def vector_slope(vector: fmpq_mat, labels):
    return max(labels[i][0] - labels[i][1] - labels[i][3]
               for i in range(vector.nrows()) if vector[i, 0])


def hstack(columns: list[fmpq_mat]) -> fmpq_mat:
    if not columns:
        return fmpq_mat(0, 0)
    result = fmpq_mat(columns[0].nrows(), len(columns))
    for j, column in enumerate(columns):
        for i in range(result.nrows()):
            result[i, j] = column[i, 0]
    return result


def quotient_complement(matrix: fmpq_mat, labels):
    """Canonical complement selected after the pure columns."""
    pure = pure_basis(matrix, labels)
    source_order = sorted(range(len(labels)), key=lambda i: (
        labels[i][0] - labels[i][1] - labels[i][3], i))
    full = ordered_kernel(matrix, source_order)
    joined = hstack(pure + full)
    reduced, rank = joined.rref()
    pivots = set(pivot_columns(reduced, rank))
    offset = len(pure)
    mixed = [vector for j, vector in enumerate(full) if offset + j in pivots]
    return pure, mixed


def board(s: int):
    left = [(q, r, epsilon) for q in range(1, s + 1)
            for r in range(1, q + 1) for epsilon in (0, 1)]
    right = [(q, r, sign) for q in range(1, s + 1)
             for r in range(1, q + 1) for sign in ("+", "-")]
    return [(ell, rho) for ell in left for rho in right]


def leading_data(vector: fmpq_mat, labels, B: int):
    support = [i for i in range(vector.nrows()) if vector[i, 0]]
    slope = vector_slope(vector, labels)
    first_wall = None
    for q in range(B, B + 2 * B + 2):
        for d in range(2, len({label[1:] for label in labels}) + 2 * B + 3):
            value = fmpq(0)
            for i in support:
                coefficient = COEFFICIENTS.coefficient(
                    labels[i][1:], d, q - labels[i][0])
                value += vector[i, 0] * fmpq(str(coefficient))
            if value:
                first_wall = (q, d, value)
                break
        if first_wall is not None:
            break
    return slope, first_wall, len(support)


def audit(s: int):
    B, _chart, labels, _rows, flint_matrix = MIXED.exact_matrix(s)
    matrix = flint_matrix
    pure, mixed = quotient_complement(matrix, labels)
    cells = board(s)
    expected = s * s * (s + 1) * (s + 1)
    assert len(cells) == len(mixed) == expected

    # This is the actual finite map Phi_s(cell_j)=[mixed_j].
    assert all(matrix * vector == fmpq_mat(matrix.nrows(), 1)
               for vector in mixed)
    pure_matrix = hstack(pure)
    combined = hstack(pure + mixed)
    assert combined.rank() == len(pure) + expected
    assert matrix.ncols() - matrix.rank() == len(pure) + expected

    data = [leading_data(vector, labels, B) for vector in mixed]
    slopes = Counter(item[0] for item in data)
    walls = Counter((item[1][0], item[1][1]) for item in data)
    supports = Counter(item[2] for item in data)

    # Page one has a previously hand-written basis.  The ordered basis need
    # not equal it, but both span the same four-dimensional quotient.
    if s == 1:
        hand = []
        for generator in MIXED.S1_MIXED:
            vector = fmpq_mat(len(labels), 1)
            for label, value in generator.items():
                vector[labels.index(label), 0] = value
            hand.append(vector)
        assert hstack(pure + hand).rank() == len(pure) + 4
        assert hstack(pure + mixed + hand).rank() == len(pure) + 4

    print({
        "s": s,
        "map": "Phi_s(cell_j) = class of j-th ordered quotient complement",
        "board_cells": len(cells),
        "pure_rank": pure_matrix.rank(),
        "image_rank_mod_pure": combined.rank() - pure_matrix.rank(),
        "quotient_dimension": matrix.ncols() - matrix.rank() - len(pure),
        "leading_slope_counts": dict(sorted(slopes.items())),
        "first_wall_position_counts": {
            str(key): value for key, value in sorted(walls.items())},
        "representative_support_sizes": dict(sorted(supports.items())),
    })


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2])
    args = parser.parse_args()
    for page in args.pages:
        audit(page)
    print("PASS over Q: actual finite mixed-board quotient maps")
