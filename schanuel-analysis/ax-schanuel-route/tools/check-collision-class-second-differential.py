#!/usr/bin/env python3
"""Audit the second differential of the q0=1 Newton collision chain.

The fixed minor used here contains every q=2 row and the q=3 rows
with spectral labels -L,...,L-4.  Its determinant is nonzero in every
tested degree and satisfies the exact first-order recurrence in Note 1036.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from pathlib import Path

from flint import fmpz_mat

HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


FIRST = load("check-collision-class-first-differential.py", "second_first")
NEWTON = FIRST.NEWTON
BASE = load("check-central-minor-vandermonde-obstruction.py", "second_bounds")


def q3_matrix(L: int):
    """Columns D_n then K_n; rows spectral labels -L-1,...,L+1."""
    indices = list(range(-L + 1, L))
    rows = list(range(-L - 1, L + 2))
    matrix = fmpz_mat(len(rows), 2 * len(indices))
    stirling = NEWTON.stirling2_table(3)
    for offset, n in enumerate(indices):
        U = (max(n - 1, 0), max(1 - n, 0), 1, 0)
        V = (max(n + 1, 0), max(-n - 1, 0), 0, 1)
        R = (1 + max(n, 0), 1 + max(-n, 0), 0, 0)
        for row_index, spectral in enumerate(rows):
            matrix[row_index, offset] = (
                NEWTON.scaled_entry(3, spectral, U, stirling)
                - NEWTON.scaled_entry(3, spectral, V, stirling)
            )
            matrix[row_index, len(indices) + offset] = (
                NEWTON.scaled_entry(3, spectral, R, stirling)
                - NEWTON.scaled_entry(3, spectral, U, stirling)
                - NEWTON.scaled_entry(3, spectral, V, stirling)
            )
    return rows, matrix


def fixed_minor(L: int):
    first = FIRST.d1_matrix(L)
    rows3, second = q3_matrix(L)
    selected_labels = list(range(-L, L - 3))
    left, right = BASE.central_bounds(L, 3)
    assert left <= selected_labels[0] and selected_labels[-1] <= right
    selected = [rows3.index(n) for n in selected_labels]
    result = fmpz_mat(first.nrows() + len(selected), first.ncols())
    for i in range(first.nrows()):
        for j in range(first.ncols()):
            result[i, j] = first[i, j]
    for out_i, source_i in enumerate(selected, first.nrows()):
        for j in range(second.ncols()):
            result[out_i, j] = second[source_i, j]
    assert result.nrows() == result.ncols() == 4 * L - 2
    return selected_labels, result


def gaussian_pivots(matrix):
    """Exact first-nonzero Gaussian pivots and actual row swaps."""
    a = [[Fraction(int(matrix[i, j])) for j in range(matrix.ncols())]
         for i in range(matrix.nrows())]
    pivots, swaps = [], []
    for k in range(len(a)):
        pivot_row = next(i for i in range(k, len(a)) if a[i][k])
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            swaps.append((k, pivot_row))
        pivot = a[k][k]
        pivots.append(pivot)
        for i in range(k + 1, len(a)):
            if not a[i][k]:
                continue
            multiplier = a[i][k] / pivot
            for j in range(k + 1, len(a)):
                a[i][j] -= multiplier * a[k][j]
            a[i][k] = 0
    return pivots, swaps


def expected_lu_certificate(L: int):
    pivots = ([Fraction(-1)] * (2 * L - 1) + [Fraction(6), Fraction(-8, 3)]
              + [Fraction(-2)] * L + [Fraction(6)] * (L - 3))
    swaps = [(3 * L - 2, 3 * L - 1), (3 * L - 1, 3 * L)]
    return pivots, swaps


def audit_parameter_count(L: int):
    first = FIRST.d1_matrix(L)
    assert first.rank() == (2 * L + 1 if L >= 3 else 2 * L)
    if L >= 3:
        # The free coordinates can be chosen as K_n, -L+3 <= n <= L-1:
        # adjoining those coordinate rows gives a square invertible system.
        count = 2 * L - 3
        augmented = fmpz_mat(first.nrows() + count, first.ncols())
        for i in range(first.nrows()):
            for j in range(first.ncols()):
                augmented[i, j] = first[i, j]
        indices = list(range(-L + 1, L))
        for out_i, n in enumerate(range(-L + 3, L), first.nrows()):
            augmented[out_i, len(indices) + indices.index(n)] = 1
        assert augmented.rank() == augmented.ncols()
    return first.ncols() - first.rank()


if __name__ == "__main__":
    # The exceptional small case L=2 has a two-dimensional first residual;
    # the full stacked map is injective, but the uniform minor below starts
    # at L=3 because d1 is not yet full row rank at L=2.
    first2 = FIRST.d1_matrix(2)
    _, second2 = q3_matrix(2)
    stacked2 = fmpz_mat(first2.nrows() + second2.nrows(), first2.ncols())
    for i in range(first2.nrows()):
        for j in range(first2.ncols()):
            stacked2[i, j] = first2[i, j]
    for i in range(second2.nrows()):
        for j in range(second2.ncols()):
            stacked2[first2.nrows() + i, j] = second2[i, j]
    assert stacked2.rank() == stacked2.ncols()
    previous = None
    for L in range(3, 31):
        residual = audit_parameter_count(L)
        labels, minor = fixed_minor(L)
        determinant = int(minor.det())
        expected = -128 * ((-12) ** (L - 3))
        assert determinant == expected
        if L <= 12:
            assert gaussian_pivots(minor) == expected_lu_certificate(L)
        if previous is not None and L >= 4:
            assert determinant == -12 * previous
        previous = determinant
        if L <= 8 or L in (10, 20, 30):
            print({"L": L, "residual": residual,
                   "q3_rows": (labels[0], labels[-1]),
                   "minor_det": determinant})
    print("PASS: q0=1 second differential fixed minors audited through L=30")
