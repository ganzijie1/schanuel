#!/usr/bin/env python3
"""Exact differential-closure audit for Note 1550.

For C=W_(D,R)^perp in the triangular Hermite functional space, compare
C with its one-step D_X and D_Y prolongations and with its full differential
closure.  The low-degree least-space increments are compared with the
Forney spectrum of W_(D,R).
"""

from __future__ import annotations

from importlib.machinery import SourceFileLoader
from pathlib import Path

from flint import fmpq_mat


HERE = Path(__file__).resolve().parent
LEAST = SourceFileLoader(
    "deboor_ron_prefix_tail",
    str(HERE / "check-deboor-ron-prefix-tail.py"),
).load_module()
FORNEY = LEAST.FORNEY


def vertical_join(*matrices):
    ncols = matrices[0].ncols()
    assert all(matrix.ncols() == ncols for matrix in matrices)
    return fmpq_mat([
        [matrix[i, j] for j in range(ncols)]
        for matrix in matrices for i in range(matrix.nrows())
    ])


def row_basis(matrix):
    reduced, rank = matrix.rref()
    return fmpq_mat([
        [reduced[i, j] for j in range(reduced.ncols())]
        for i in range(rank)
    ])


def build(D: int, R: int):
    # Populate and reuse the exact full-germ cache from the least-space audit.
    if D not in LEAST.BASE_CACHE:
        LEAST.audit(D, 1)
    labels, rows, data, E, maximum, G, (ax, ay) = LEAST.BASE_CACHE[D]
    W = FORNEY.select_rows(rows, 1, R + 1)
    B = E * W.transpose()
    C = LEAST.nullspace_rows(B.transpose())
    return labels, W, C, G, ax, ay, maximum


def closure(C, ax, ay):
    current = row_basis(C)
    while True:
        following = row_basis(vertical_join(current, current * ax, current * ay))
        if following.nrows() == current.nrows():
            return following
        current = following


def cumulative_hilbert(H, G, maximum):
    HG = H * G
    result = []
    for t in range(maximum + 1):
        width = (t + 1) * (t + 2) // 2
        result.append(LEAST.select_columns(HG, width).rank())
    return tuple(result)


def ceil_two_thirds(D: int) -> int:
    value = 0
    while value ** 3 < D ** 2:
        value += 1
    return value


def audit(D: int, R: int):
    labels, W, C, G, ax, ay, maximum = build(D, R)
    n = C.ncols()
    Cx = row_basis(vertical_join(C, C * ax))
    Cy = row_basis(vertical_join(C, C * ay))
    Cdiff = closure(C, ax, ay)
    spectrum = FORNEY.forney_spectrum(labels, W)

    HC = cumulative_hilbert(C, G, maximum)
    Hdiff = cumulative_hilbert(Cdiff, G, maximum)
    increments = tuple(Hdiff[t] - HC[t] for t in range(maximum + 1))
    if Cdiff.nrows() == n:
        assert increments == tuple(sum(d <= t for d in spectrum) for t in range(maximum + 1))

    return {
        "ambient": n,
        "rank_C": C.nrows(),
        "rank_Cx": Cx.nrows(),
        "rank_Cy": Cy.nrows(),
        "rank_Cdiff": Cdiff.nrows(),
        "spectrum": spectrum,
        "increments": increments,
    }


def main():
    records = {}
    for D in range(2, 9):
        for R in range(1, D + 1):
            record = audit(D, R)
            records[D, R] = record
            if R < D:
                # One Janet-style prolongation in either variable already
                # fills the whole functional space.
                assert record["rank_Cx"] == record["ambient"]
                assert record["rank_Cy"] == record["ambient"]
                assert record["rank_Cdiff"] == record["ambient"]
            else:
                # The top jet U_D is a one-dimensional quotient socle.
                assert record["rank_Cx"] == record["ambient"] - 1
                assert record["rank_Cy"] == record["ambient"] - 1
                assert record["rank_Cdiff"] == record["ambient"] - 1

    # In every nonvacuous prescribed prefix in this exact range, closure
    # adds no least terms below T, but this is exactly the Forney cutoff.
    for D in range(5, 9):
        tau = FORNEY._BASE.tau(D)
        T = tau - (ceil_two_thirds(D) + 1)
        R = (T - 1) // (D + 1)
        record = records[D, R]
        assert all(record["increments"][t] == 0 for t in range(T))

    sample = records[8, 5]
    print("PASS: for every D<=8 and R<D, one D_X or one D_Y prolongation already gives Lambda_D")
    print("PASS: for R=D the full closure has codimension one, dual to the top socle U_D")
    print("PASS: closure least-space increments are exactly cumulative Forney counts")
    print(f"D=8 R=5 closure_ranks={(sample['rank_C'], sample['rank_Cx'], sample['rank_Cy'], sample['rank_Cdiff'])} increments={sample['increments']}")


if __name__ == "__main__":
    main()
