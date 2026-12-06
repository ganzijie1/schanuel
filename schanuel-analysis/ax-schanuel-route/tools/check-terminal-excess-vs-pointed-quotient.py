#!/usr/bin/env python3
"""Exact small-L separation of terminal excess and pointed quotient."""

from __future__ import annotations

import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load("analyze-logproduct-stirling-hilbert.py", "terminal_analyzer")
GENERATORS = load("check-minimal-42-chart-generators.py", "terminal_generators")
CENTERED = load("check-logproduct-centered-stirling.py", "terminal_centered")
MINOR = load("analyze-terminal-full-minor.py", "terminal_minor")


def source_by_rows(basis, labels, sparse_rows, prime):
    matrix = nmod_mat(len(basis), len(labels), prime)
    for row_index, row in enumerate(sparse_rows):
        for column, value in row.items():
            matrix[column, row_index] = value
    return matrix


def relation_columns(degree, cutoff, labels, prime):
    label_index = {label: index for index, label in enumerate(labels)}
    columns, _names = GENERATORS.candidates(degree, cutoff)
    matrix = nmod_mat(len(labels), len(columns), prime)
    for column, relation in enumerate(columns):
        for label, value in relation.items():
            matrix[label_index[label], column] = (
                (value.numerator % prime)
                * pow(value.denominator % prime, -1, prime)
            ) % prime
    return matrix


def dense_row(sparse, columns):
    row = [0] * columns
    for column, value in sparse.items():
        row[column] = value
    return row


def restriction_defect(source_matrix, vectors, old_indices, prime):
    restricted = nmod_mat(source_matrix.ncols(), vectors.ncols(), prime)
    for row in old_indices:
        for column in range(vectors.ncols()):
            restricted[row, column] = vectors[row, column]
    return source_matrix * restricted


def quota_indices(degree, terminal_order, labels, old_rank):
    central_old = []
    for index, (order, exponent) in enumerate(labels):
        if order >= terminal_order:
            continue
        left, right = MINOR.central_bounds(degree, order)
        if left <= exponent <= right:
            central_old.append(index)

    assert len(central_old) == old_rank
    even, odd, trace = MINOR.parity_quotas(
        degree, terminal_order, len(central_old)
    )
    left, right = MINOR.central_bounds(degree, terminal_order)
    base = left
    if trace > 0 and base % 2:
        base += 1
    elif trace < 0 and base % 2 == 0:
        base += 1
    exponents = (
        [n for n in range(base, right + 1) if n % 2 == 0][:even]
        + [n for n in range(base, right + 1) if n % 2 != 0][:odd]
    )
    exponent_set = set(exponents)
    quota = [
        index for index, label in enumerate(labels)
        if label[0] == terminal_order and label[1] in exponent_set
    ]
    return central_old, quota, sorted(exponents)


def check_case(degree: int, prime: int):
    block = 2 * degree + 1
    cutoff = (degree + 1) * block
    terminal_order = cutoff - 1
    basis, labels, sparse_rows = ANALYZER.labeled_rows(degree, cutoff, prime)
    source = source_by_rows(basis, labels, sparse_rows, prime)

    old_indices = [
        index for index, label in enumerate(labels)
        if label[0] < terminal_order
    ]
    shell_indices = [
        index for index, label in enumerate(labels)
        if label[0] == terminal_order
    ]
    old_rows = nmod_mat(
        [dense_row(sparse_rows[index], len(basis)) for index in old_indices],
        prime,
    )
    full_rows = nmod_mat(
        [dense_row(row, len(basis)) for row in sparse_rows], prime
    )
    old_rank = old_rows.rank()
    full_rank = full_rows.rank()
    pointed_carrier = len(basis) - old_rank
    assert full_rank == len(basis)
    assert full_rank - old_rank == pointed_carrier

    kernel, full_nullity = source.nullspace()
    assert full_nullity == len(labels) - full_rank
    old_nullity = len(old_indices) - old_rank
    new_relation_quotient = full_nullity - old_nullity
    assert new_relation_quotient == len(shell_indices) - pointed_carrier

    candidates = relation_columns(degree, cutoff, labels, prime)
    old_candidate_count = len(GENERATORS.candidates(degree, cutoff - 1)[0])
    assert old_candidate_count == old_nullity
    assert candidates.rank() == candidates.ncols()
    assert source * candidates == nmod_mat(len(basis), candidates.ncols(), prime)
    new_boundary = candidates.ncols() - old_candidate_count
    excess = full_nullity - candidates.ncols()
    assert new_relation_quotient == new_boundary + excess

    # The centered anchor is nonzero in V/im(J_<).
    anchor = dense_row(CENTERED.centered_anchor(basis, prime), len(basis))
    anchor_gain = nmod_mat(
        [dense_row(sparse_rows[index], len(basis)) for index in old_indices]
        + [anchor],
        prime,
    ).rank() - old_rank
    assert anchor_gain == 1

    # The canonical quota rows give an isomorphism onto the pointed carrier.
    central_old, quota, quota_exponents = quota_indices(
        degree, terminal_order, labels, old_rank
    )
    selected = central_old + quota
    selected_rank = nmod_mat(
        [dense_row(sparse_rows[index], len(basis)) for index in selected],
        prime,
    ).rank()
    assert len(quota) == pointed_carrier
    assert selected_rank == len(basis)

    # Deleting the terminal coefficients of a relation is not a contraction.
    full_defect = restriction_defect(source, kernel, old_indices, prime).rank()
    boundary_defect = restriction_defect(
        source, candidates, old_indices, prime
    ).rank()
    residual_defect = full_defect - boundary_defect
    assert full_defect == new_relation_quotient
    assert boundary_defect == new_boundary
    assert residual_defect == excess

    return {
        "L": degree,
        "prime": prime,
        "T": cutoff,
        "source_dimension": len(basis),
        "terminal_shell": len(shell_indices),
        "pointed_carrier": pointed_carrier,
        "new_relation_quotient": new_relation_quotient,
        "new_boundary": new_boundary,
        "terminal_excess": excess,
        "anchor_gain": anchor_gain,
        "quota_exponents": quota_exponents,
        "restriction_defect": (
            full_defect,
            boundary_defect,
            residual_defect,
        ),
    }


if __name__ == "__main__":
    expected = {
        2: (33, 17, 16, 6, 10),
        3: (61, 23, 38, 10, 28),
    }
    for prime in (1_000_003, 1_000_033):
        for degree in (2, 3):
            result = check_case(degree, prime)
            observed = (
                result["terminal_shell"],
                result["pointed_carrier"],
                result["new_relation_quotient"],
                result["new_boundary"],
                result["terminal_excess"],
            )
            assert observed == expected[degree]
            print(result, flush=True)
    print("terminal excess versus pointed quotient: all checks passed")
