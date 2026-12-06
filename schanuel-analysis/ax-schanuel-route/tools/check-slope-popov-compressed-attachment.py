#!/usr/bin/env python3
"""Build the exact slopewise Popov compression of the v=1 attachment.

The matrix is formed directly in (alpha,d) coordinates.  In each alpha
sector we quotient by the actual v=0 polynomial image using its left
nullspace, then insert all Hermite levels of the interior and missing v=1
columns.  Hence its ranks equal the original quotient ranks, but all v=0
columns have been removed.
"""

from __future__ import annotations

import argparse
from math import comb, factorial

from flint import nmod_mat


def charts(s):
    D = 2 * s + 1
    v0 = [(a, 0) for a in range(2, D + 1)]
    for r in range(1, s + 1):
        v0.extend([(D - r, r), (D - r - 1, r)])
    interior = [(a, 0) for a in range(2 * s - 2)]
    missing = []
    for m in range(1, s + 1):
        missing.extend([(2 * s - m, m - 1),
                        (2 * s - m - 1, m - 1)])
    return v0, interior, missing


def polynomial_column(D, a, r, shift, degrees, prime):
    index = {degree: i for i, degree in enumerate(degrees)}
    out = nmod_mat(len(degrees), 1, prime)
    for i in range(r + 1):
        for j in range(D - a + 1):
            degree = shift + a + r + i + j
            if degree in index:
                row = index[degree]
                out[row, 0] = (int(out[row, 0])
                               + comb(r, i) * 2 ** (r - i)
                               * comb(D - a, j))
    return out


def hstack(columns, nrows, prime):
    out = nmod_mat(nrows, len(columns), prime)
    for j, column in enumerate(columns):
        for i in range(nrows):
            out[i, j] = column[i, 0]
    return out


def build(s, prime):
    B = s * s + 3 * s + 1
    R = 2 * s * (s + 2)
    D = 2 * s + 1
    v0, interior, missing = charts(s)

    sectors = []
    total_rows = 0
    for alpha in range(2 - (B - 1), R + 2):
        degrees = [d for d in range(2, R + 2)
                   if 0 <= d - alpha < B]
        if not degrees:
            continue
        active = [(a, r) for a, r in v0 if 0 <= a - alpha < B]
        columns = [polynomial_column(D, a, r, 0, degrees, prime)
                   for a, r in active]
        v0_matrix = hstack(columns, len(degrees), prime)
        padded_kernel, nullity = v0_matrix.transpose().nullspace()
        left_kernel = nmod_mat(padded_kernel.nrows(), nullity, prime)
        for i in range(padded_kernel.nrows()):
            for j in range(nullity):
                left_kernel[i, j] = padded_kernel[i, j]
        quotient = left_kernel.transpose()
        assert quotient.nrows() == nullity
        sectors.append((alpha, degrees, quotient, total_rows))
        total_rows += nullity

    labels = []
    for u in range(B):
        labels.extend(("interior", u, a, r) for a, r in interior)
    for u in range(B):
        labels.extend(("missing", u, a, r) for a, r in missing)

    matrix = nmod_mat(total_rows, len(labels), prime)
    for j, (_kind, u, a, r) in enumerate(labels):
        lam = u - a
        for alpha, degrees, quotient, offset in sectors:
            level = alpha + lam
            if level < 1:
                continue
            vector = polynomial_column(D, a, r, 2 * level, degrees, prime)
            scalar = pow(factorial(level) % prime, -1, prime)
            projected = quotient * vector
            for i in range(projected.nrows()):
                matrix[offset + i, j] = int(projected[i, 0]) * scalar
    return B, interior, missing, labels, matrix


def select_columns(matrix, indices, prime):
    out = nmod_mat(matrix.nrows(), len(indices), prime)
    for i in range(matrix.nrows()):
        for j, old in enumerate(indices):
            out[i, j] = matrix[i, old]
    return out


def audit(s, prime):
    B, interior, missing, labels, matrix = build(s, prime)
    base_indices = [i for i, label in enumerate(labels)
                    if label[0] == "interior"]
    base = select_columns(matrix, base_indices, prime)
    base_rank = base.rank()
    profile = []
    for U in range(B):
        indices = base_indices + [
            i for i, label in enumerate(labels)
            if label[0] == "missing" and label[1] <= U
        ]
        profile.append(select_columns(matrix, indices, prime).rank() - base_rank)
    expected_total = s * (2 * s * s - s + 3)
    expected = [min(2 * s * (U + 1), expected_total) for U in range(B)]
    assert profile == expected
    expected_rows = 2 * s * s * B + 3 * s * (s + 1)
    assert matrix.nrows() == expected_rows
    assert base_rank == 2 * s * (s * s - 1)
    return {"s": s, "compressed_rows": matrix.nrows(),
            "interior_rank_after_v0": base_rank,
            "quotient_total": profile[-1],
            "profile_verified": True}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4])
    parser.add_argument("--prime", type=int, default=1009)
    args = parser.parse_args()
    for value in args.s:
        print(audit(value, args.prime), flush=True)
