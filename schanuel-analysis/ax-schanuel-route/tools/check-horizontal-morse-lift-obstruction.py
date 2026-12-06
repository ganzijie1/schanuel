#!/usr/bin/env python3
"""Exact obstruction to lifting the raw horizontal Morse matching.

The source and target use their own two-thirds high windows.  Columns are
written in the central Newton bases and transported by the complete monic
normal form of Note 1548.  A raw noncritical column is one which is neither
the lower endpoint of its source layer nor a multiple of p.
"""

from __future__ import annotations

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


NF = load("full_newton_nf", "check-full-newton-difference-normal-form.py")
BOCK = load(
    "periodic_bockstein", "check-periodic-hermite-first-bockstein-rank.py"
)


def mod_fraction(x: Fraction, p: int) -> int:
    return (x.numerator % p) * pow(x.denominator % p, -1, p) % p


def rref_mod(matrix: list[list[int]], p: int):
    A = [[x % p for x in row] for row in matrix]
    rows = len(A)
    cols = len(A[0]) if rows else 0
    pivot_columns: list[int] = []
    rank = 0
    for col in range(cols):
        pivot = next((i for i in range(rank, rows) if A[i][col]), None)
        if pivot is None:
            continue
        A[rank], A[pivot] = A[pivot], A[rank]
        inverse = pow(A[rank][col], -1, p)
        A[rank] = [(inverse * x) % p for x in A[rank]]
        for i in range(rows):
            if i != rank and A[i][col]:
                scalar = A[i][col]
                A[i] = [
                    (x - scalar * y) % p for x, y in zip(A[i], A[rank])
                ]
        pivot_columns.append(col)
        rank += 1
        if rank == rows:
            break
    return A, pivot_columns


def moving_window_matrix(D: int, p: int):
    source = NF.high_monomials(D)
    target = NF.high_monomials(D - 1)
    target_index = {cell: i for i, cell in enumerate(target)}
    matrix = [[0] * len(source) for _ in target]
    for j, (q, v) in enumerate(source):
        layers = NF.reduced_newton_layers(D, 1, q, v, source_newton=True)
        for w, polynomial in layers.items():
            for k, coefficient in enumerate(polynomial):
                i = target_index.get((k, w))
                if i is not None:
                    matrix[i][j] = mod_fraction(coefficient, p)
    return source, target, matrix


def raw_critical_indices(source: list[tuple[int, int]], p: int) -> set[int]:
    lower: dict[int, int] = {}
    for q, v in source:
        lower[v] = min(lower.get(v, q), q)
    return {
        j for j, (q, v) in enumerate(source) if q == lower[v] or q % p == 0
    }


def column_submatrix(matrix: list[list[int]], columns: list[int]):
    return [[row[j] for j in columns] for row in matrix]


def null_vector(matrix: list[list[int]], p: int) -> list[int]:
    reduced, pivots = rref_mod(matrix, p)
    number_columns = len(matrix[0]) if matrix else 0
    free = [j for j in range(number_columns) if j not in pivots]
    assert free
    chosen = free[0]
    vector = [0] * number_columns
    vector[chosen] = 1
    for row, pivot in reversed(list(enumerate(pivots))):
        vector[pivot] = -sum(
            reduced[row][j] * vector[j] for j in free
        ) % p
    assert all(
        sum(row[j] * vector[j] for j in range(number_columns)) % p == 0
        for row in matrix
    )
    return vector


def audit_minimal_obstruction() -> None:
    # D=4 has no prime D<p<T.  Thus D=5,p=7 is the first relevant pair.
    assert NF.cutoff(4)[1] == 5
    assert not list(sp.primerange(5, 5))

    D, p = 5, 7
    h, T = NF.cutoff(D)
    assert (h, T) == (4, 8)
    source, target, matrix = moving_window_matrix(D, p)
    critical = raw_critical_indices(source, p)
    matched = [j for j in range(len(source)) if j not in critical]
    matched_matrix = column_submatrix(matrix, matched)
    _, pivots = rref_mod(matched_matrix, p)
    assert (len(source), len(target), len(critical), len(matched)) == (23, 20, 8, 15)
    assert len(pivots) == 14

    relation = null_vector(matched_matrix, p)
    labelled_relation = {
        source[matched[j]]: coefficient
        for j, coefficient in enumerate(relation)
        if coefficient
    }
    assert labelled_relation == {(5, 4): 2, (5, 5): 1}

    # Record the two complete high normal-form columns, not only their sum.
    first = [row[source.index((5, 4))] for row in matrix]
    second = [row[source.index((5, 5))] for row in matrix]
    assert all((2 * a + b) % p == 0 for a, b in zip(first, second))
    first_support = [(target[i], value) for i, value in enumerate(first) if value]
    second_support = [(target[i], value) for i, value in enumerate(second) if value]
    assert first_support == [
        ((1, 4), 5), ((2, 4), 3), ((3, 4), 3), ((4, 4), 5)
    ]
    assert second_support == [
        ((1, 4), 4), ((2, 4), 1), ((3, 4), 1), ((4, 4), 4)
    ]

    # The forced p-Bockstein quotient exists and the selected one-row prefix
    # still survives.  Hence the obstruction is to the ambient matching
    # comparison, not a rank counterexample for the mixed prefix itself.
    labels, saturated, forced = BOCK.saturated_matrix(D, h, p)
    assert labels == source
    assert forced == [True]
    assert saturated.rank() == 1
    assert int(saturated[0, source.index((5, 4))]) == 0
    assert int(saturated[0, source.index((5, 5))]) == 0

    print("D p source target raw-critical raw-matched matched-rank")
    print(D, p, len(source), len(target), len(critical), len(matched), len(pivots))
    print("kernel relation:", labelled_relation)
    print("first column:", first_support)
    print("second column:", second_support)
    print("PASS: the raw horizontal unit matching has no left inverse after full normal form")
    print("PASS: the saturated D=5 mixed prefix nevertheless has rank one")


if __name__ == "__main__":
    audit_minimal_obstruction()
