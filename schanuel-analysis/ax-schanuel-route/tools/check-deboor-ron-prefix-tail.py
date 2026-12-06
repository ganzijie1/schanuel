#!/usr/bin/env python3
"""Exact de Boor--Ron least-space audit for compatible-jet prefixes.

The triangular Hermite functional lambda_(s,k,j) is represented by the
germ X^j exp(kX+sY).  For W_R=span(U_1,...,U_R), put C=W_R^perp in the
full Hermite data space Lambda.  This script compares the cumulative
Hilbert difference Lambda_downarrow/C_downarrow with the Forney spectrum
of W_R and checks differential invariance of C.
"""

from __future__ import annotations

from importlib.machinery import SourceFileLoader
from math import factorial
from pathlib import Path

from flint import fmpq, fmpq_mat


HERE = Path(__file__).resolve().parent
FORNEY = SourceFileLoader(
    "compatible_jet_forney",
    str(HERE / "analyze-compatible-jet-forney-spectrum.py"),
).load_module()

BASE_CACHE = {}


def data_indices(D: int):
    return [
        (s, k, j)
        for s in range(D + 1)
        for k in range(s + 1)
        for j in range(D - s + 1)
    ]


def hermite_matrix(labels, data):
    """Matrix lambda_(s,k,j)(K^q S^v)."""
    rows = []
    for s, k, j in data:
        row = []
        for q_degree, v_degree in labels:
            if q_degree < j:
                row.append(0)
            else:
                row.append(
                    factorial(q_degree) // factorial(q_degree - j)
                    * k ** (q_degree - j) * s ** v_degree
                )
        rows.append(row)
    return fmpq_mat(rows)


def germ_coefficients(data, monomials):
    """Coefficients of X^a Y^b in X^j exp(kX+sY)."""
    rows = []
    for s, k, j in data:
        row = []
        for a, b in monomials:
            if a < j:
                row.append(fmpq(0))
            else:
                row.append(
                    fmpq(k ** (a - j), factorial(a - j))
                    * fmpq(s ** b, factorial(b))
                )
        rows.append(row)
    return fmpq_mat(rows)


def select_columns(matrix, width: int):
    return fmpq_mat([
        [matrix[i, j] for j in range(width)]
        for i in range(matrix.nrows())
    ])


def nullspace_rows(matrix):
    """Rows form a basis for the right nullspace of matrix."""
    reduced, rank = matrix.rref()
    pivots = []
    for i in range(rank):
        pivots.append(next(j for j in range(matrix.ncols()) if reduced[i, j]))
    pivot_set = set(pivots)
    rows = []
    for free in range(matrix.ncols()):
        if free in pivot_set:
            continue
        vector = [fmpq(0) for _ in range(matrix.ncols())]
        vector[free] = 1
        for i, pivot in enumerate(pivots):
            vector[pivot] = -reduced[i, free]
        rows.append(vector)
    return fmpq_mat(rows)


def horizontal_join(left, right):
    assert left.nrows() == right.nrows()
    return fmpq_mat([
        [left[i, j] for j in range(left.ncols())]
        + [right[i, j] for j in range(right.ncols())]
        for i in range(left.nrows())
    ])


def derivative_matrices(data):
    """D_X g_i=sum A_X[i,l]g_l and similarly for D_Y."""
    index = {entry: i for i, entry in enumerate(data)}
    n = len(data)
    ax = [[0 for _ in range(n)] for _ in range(n)]
    ay = [[0 for _ in range(n)] for _ in range(n)]
    for i, (s, k, j) in enumerate(data):
        ax[i][i] = k
        ay[i][i] = s
        if j:
            ax[i][index[s, k, j - 1]] = j
    return fmpq_mat(ax), fmpq_mat(ay)


def audit(D: int, R: int):
    if D not in BASE_CACHE:
        labels, rows = FORNEY.compatible_rows(D, None)
        data = data_indices(D)
        E = hermite_matrix(labels, data)
        assert E.nrows() == E.ncols() == len(labels) and E.rank() == len(labels)
        maximum = max(q_degree + v_degree for q_degree, v_degree in labels)
        monomials = [
            (degree - b, b) for degree in range(maximum + 1)
            for b in range(degree + 1)
        ]
        G = germ_coefficients(data, monomials)
        BASE_CACHE[D] = labels, rows, data, E, maximum, G, derivative_matrices(data)
    labels, rows, data, E, maximum, G, (ax, ay) = BASE_CACHE[D]
    W = FORNEY.select_rows(rows, 1, R + 1)

    # Columns are the full Hermite data vectors of U_1,...,U_R.
    B = E * W.transpose()
    assert B.rank() == R
    C = nullspace_rows(B.transpose())
    assert C.nrows() == len(data) - R and (C * B).rank() == 0

    spectrum = FORNEY.forney_spectrum(labels, W)
    CG = C * G

    full_hilbert = []
    constraint_hilbert = []
    for t in range(maximum + 1):
        width = (t + 1) * (t + 2) // 2
        Gt = select_columns(G, width)
        full_rank = Gt.rank()
        constraint_rank = select_columns(CG, width).rank()
        ferrers_count = sum(q_degree + v_degree <= t for q_degree, v_degree in labels)
        assert full_rank == ferrers_count
        assert full_rank - constraint_rank == sum(index <= t for index in spectrum)
        full_hilbert.append(full_rank)
        constraint_hilbert.append(constraint_rank)

    dx_invariant = horizontal_join(B, ax * B).rank() == R
    dy_invariant = horizontal_join(B, ay * B).rank() == R
    return {
        "spectrum": spectrum,
        "full": tuple(full_hilbert),
        "constraint": tuple(constraint_hilbert),
        "dx_invariant": dx_invariant,
        "dy_invariant": dy_invariant,
    }


def main():
    records = {}
    for D in range(1, 9):
        for R in range(1, D + 1):
            records[D, R] = audit(D, R)

    assert records[1, 1]["dx_invariant"] and records[1, 1]["dy_invariant"]
    assert not records[2, 1]["dx_invariant"]
    assert not records[2, 1]["dy_invariant"]

    sample = records[8, 5]
    assert sample["spectrum"] == (23, 24, 24, 24, 25)
    cumulative_difference = tuple(
        sample["full"][t] - sample["constraint"][t]
        for t in range(len(sample["full"]))
    )
    print("PASS: least-space Hilbert differences equal Forney counts for all D<=8 and 1<=R<=D")
    print("PASS: full least-space Hilbert functions equal the Ferrers degree counts")
    print("PASS: C is D_X- and D_Y-invariant at (D,R)=(1,1), but neither at (2,1)")
    print(f"D=8 R=5 spectrum={sample['spectrum']} cumulative_difference={cumulative_difference}")


if __name__ == "__main__":
    main()
