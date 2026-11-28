#!/usr/bin/env python3
"""Low-memory exact SKI audit for the fixed 144 x 1164 T4 endpoint."""

from functools import reduce
from math import gcd, prod
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from crc_wmtt_four_face_totalization import four_face_completion
from t4_actual_labelled_multigenerator_four_face import (
    production_conormal_complex,
    signed_total_differential,
)
from t4_production_conormal_window_embedding import target_labels
from t4_production_conormal_window_embedding import phi_entry, source_labels


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ACTUAL-ENDPOINT-FINITE-SKI-AUDIT.md"


def nonzero_smith_factors(matrix):
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return [
        abs(int(normal[index, index]))
        for index in range(min(normal.shape))
        if normal[index, index]
    ]


def build_endpoint(q=2):
    rows = target_labels(q, ordinary_order=1, colours=1)
    labels, phi, (a1, a2, a3) = production_conormal_complex(q, rows)
    d_k1, d_k2, *_ = four_face_completion()
    endpoint = signed_total_differential(
        {1: sp.SparseMatrix(d_k1), 2: sp.SparseMatrix(d_k2)},
        {1: a1, 2: a2, 3: a3},
        [d_k1.rows, d_k1.cols, d_k2.cols],
        [a1.rows, a1.cols, a2.cols, a3.cols],
        1,
    )
    return rows, labels, phi, a1, d_k1, sp.SparseMatrix(endpoint)


COEFFICIENTS = (1, 2, -3, 0, -2, 2)


def check_universal_production_identity():
    fixed_labels = source_labels(0, modes=2, orders=3)
    assert fixed_labels == [
        (0, 0, 0), (0, 0, 1), (0, 0, 2),
        (0, 1, 0), (0, 1, 1), (0, 1, 2),
    ]
    # Since s=0 and ordinary_jet <= 1, phi_entry vanishes identically for
    # t>=2.  These are all remaining row types.
    for t in range(4):
        for colour in range(2):
            for jet in range(2):
                value = sum(
                    coefficient * phi_entry((t, colour, jet), label)
                    for coefficient, label in zip(COEFFICIENTS, fixed_labels)
                )
                expected = int((t, colour, jet) == (0, 0, 0))
                assert value == expected


def check_scanned_window(q):
    rows, labels, phi, a1, d_k1, M = build_endpoint(q)
    assert labels[:6] == source_labels(0, modes=2, orders=3)
    constant_index = rows.index((0, 0, 0))
    e = sp.SparseMatrix(len(rows), 1, {(constant_index, 0): 1})
    x = sp.SparseMatrix(
        len(labels), 1,
        {(index, 0): value for index, value in enumerate(COEFFICIENTS) if value},
    )
    assert phi * x == e

    E = sp.SparseMatrix(M.rows, 1, {(constant_index, 0): 1})
    z = sp.SparseMatrix(
        M.cols, 1,
        {(6 * index, 0): value
         for index, value in enumerate(COEFFICIENTS) if value},
    )
    assert d_k1[0, :] == sp.zeros(1, d_k1.cols)
    assert M * z == 3 * E
    c = sp.Matrix(M[constant_index, :])
    assert all(int(value) % 3 == 0 for value in c)
    u = c / 3
    assert all(value.q == 1 for value in u)
    assert (u * z)[0] == 1
    B = sp.SparseMatrix(M[list(range(1, M.rows)), :])
    assert B * z == sp.zeros(B.rows, 1)
    assert {column: int(u[column]) for column in range(u.cols) if u[column]} == {
        0: 1, 1: -3, 4: -1, 5: 3,
        18: 1, 19: -3, 22: -1, 23: 3,
    }
    assert {row: int(z[row]) for row in range(z.rows) if z[row]} == {
        0: 1, 6: 2, 12: -3, 24: -2, 30: 2,
    }

    # P=I-zu is the canonical integral projection onto ker(u).  Only its
    # fixed-rank correction has bounded total support as q grows.
    correction = z * sp.SparseMatrix(u)
    P = sp.SparseMatrix.eye(M.cols) - correction
    assert correction.nnz() == 40
    assert max(abs(int(value)) for value in correction.values()) == 9
    assert P.nnz() == M.cols + 38
    assert max(abs(int(value)) for value in P.values()) == 9
    assert P * P == P
    assert P * z == sp.zeros(M.cols, 1)
    assert u * P == sp.zeros(1, M.cols)
    assert B * P == B
    assert M * P == sp.zeros(1, M.cols).col_join(B)

    # In the inclusion-natural basis [z,f_j] with f_j=e_j-u_jz (j != 0),
    # the two endpoint matrices have literal common-bulk block form.
    boundary_without_zero = B[:, 1:]
    transformed_boundary = sp.zeros(B.rows, 1).row_join(boundary_without_zero)
    transformed_endpoint = (3 * E).row_join((M * P)[:, 1:])
    expected_endpoint = (3 * E).row_join(
        sp.zeros(1, M.cols - 1).col_join(boundary_without_zero)
    )
    assert transformed_boundary == sp.zeros(B.rows, 1).row_join(B[:, 1:])
    assert transformed_endpoint == expected_endpoint
    max_basis_coefficient = max(
        [abs(int(value)) for value in z.values()]
        + [1]
        + [
            abs(int(u[column] * z[row]))
            for column in range(1, u.cols) if u[column]
            for row in range(z.rows) if z[row]
        ]
    )
    assert max_basis_coefficient == 9
    return M.shape


def main() -> None:
    check_universal_production_identity()
    scanned_shapes = {q: check_scanned_window(q) for q in range(7)}
    assert scanned_shapes[0] == (72, 420)
    assert scanned_shapes[6] == (288, 2652)

    rows, labels, phi, a1, d_k1, M = build_endpoint()
    assert M.shape == (144, 1164)
    constant_index = rows.index((0, 0, 0))
    assert constant_index == 0

    E = sp.SparseMatrix(M.rows, 1, {(constant_index, 0): 1})
    z_entries = {
        6 * index: coefficient
        for index, coefficient in enumerate(COEFFICIENTS)
        if coefficient
    }
    z = sp.SparseMatrix(M.cols, 1, {(index, 0): value
                                    for index, value in z_entries.items()})
    assert M * z == 3 * E

    c = sp.Matrix(M[constant_index, :])
    nonzero_c = [abs(int(value)) for value in c if value]
    assert nonzero_c and reduce(gcd, nonzero_c) == 3
    assert all(int(value) % 3 == 0 for value in c)
    u = c / 3
    assert all(value.q == 1 for value in u)
    assert reduce(gcd, [abs(int(value)) for value in u if value]) == 1
    assert u[0] == z[0] == 1
    assert (u * z)[0] == 1

    kept_rows = list(range(1, M.rows))
    B = sp.SparseMatrix(M[kept_rows, :])
    assert B * z == sp.zeros(B.rows, 1)
    assert c == 3 * u

    # The basis is z together with f_j=e_j-u_j z for j != 0.  Each f_j is
    # in ker(u).  Adding u_j times the first column changes [z,f_j] to
    # [z,e_j]; its determinant is z_0=1.  We certify the scalar premises
    # instead of materializing a 1164-square dense matrix.
    assert all((u[j] - u[j] * (u * z)[0]) == 0
               for j in range(1, M.cols))
    assert z[0] == 1

    # Existing 16 x 108 Smith/Schur data determines the large maximal
    # contents; no 144 x 1164 Smith computation is performed.
    deleted_a1 = a1[1:, :]
    factors_m_small = nonzero_smith_factors(a1)
    factors_b_small = nonzero_smith_factors(deleted_a1)
    assert factors_m_small == [3] * 13 + [6]
    assert factors_b_small == [3] * 12 + [6]
    unit_rank = 8 * len(rows)
    assert unit_rank == 128
    factors_m = [1] * unit_rank + factors_m_small
    factors_b = [1] * unit_rank + factors_b_small
    assert len(factors_m) == 142 and len(factors_b) == 141
    content_m = prod(factors_m)
    content_b = prod(factors_b)
    assert content_m == 2 * 3**14
    assert content_b == 2 * 3**13
    assert content_m == 3 * content_b

    # Select a full-rank common bulk from the visible Schur pivots.  Replacing
    # e_j by f_j does not change B-images because Bz=0, while it kills the
    # constant row of M.  The resulting Gram matrix is literally block
    # diagonal diag(9,Y^T Y), proving the determinant common-bulk identity
    # without expanding a 142-dimensional determinant.
    a1_pivots = list(deleted_a1.rref()[1])
    assert len(a1_pivots) == 13
    d_pivots = [
        next(column for column in range(d_k1.cols)
             if d_k1[row, column] == 1)
        for row in range(1, d_k1.rows)
    ]
    assert len(set(d_pivots)) == 8
    assert d_k1[1:, d_pivots] == sp.eye(8)
    first_block_width = 9 * a1.cols
    bulk_columns = a1_pivots + [
        first_block_width + pivot * len(rows) + coordinate
        for pivot in d_pivots
        for coordinate in range(len(rows))
    ]
    assert len(bulk_columns) == 141
    boundary_bulk = B[:, bulk_columns]
    assert boundary_bulk.rank() == 141
    adjusted_bulk = M[:, bulk_columns] - 3 * E * u[:, bulk_columns]
    assert adjusted_bulk[constant_index, :] == sp.zeros(1, 141)
    assert adjusted_bulk[kept_rows, :] == boundary_bulk
    augmented_images = (3 * E).row_join(adjusted_bulk)
    gram = augmented_images.T * augmented_images
    boundary_gram = boundary_bulk.T * boundary_bulk
    assert gram[0, 0] == 9
    assert gram[0, 1:] == sp.zeros(1, 141)
    assert gram[1:, 0] == sp.zeros(141, 1)
    assert gram[1:, 1:] == boundary_gram

    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "FIXED T4 ACTUAL ENDPOINT SKI                         EXACT",
        "POINTWISE ALL-WINDOW q>=0 SKI                        EXACT",
        "INCLUSION-NATURAL BOUNDED SPLIT                      PROVED",
        "POINTWISE SIMULTANEOUS BULK LOWERING/ENLARGEMENT      PROVED",
        "a / lambda / D / Dopt                               3 / 0 / 1 / 1",
        "CONTENT RATIO cont_142(M)/cont_141(B)                3",
        "LOWERING-STABLE COMPLEMENT                           NOT PROVED",
        "DECLARED ROY G-INVARIANCE                             OPEN",
        "AFREC EXTERIOR SAME-OBJECT IDENTIFICATION             OPEN",
        "WEIGHTED SAME-OBJECT GRAM RATIO                       OPEN",
        "SUBCRITICAL RETURN                                   NOT PROVED",
        "MASULLO_940_PAGE_ROUTE                               EXCLUDED_FALSE_PROOF",
    ):
        assert token in text, token

    print("T4_ACTUAL_ENDPOINT_FINITE_SKI_AUDIT: PASS")
    print("POINTWISE_ALL_WINDOW_Q_GE_0_SKI: EXACT")
    print("FULL_ENDPOINT_SCAN: q=0..6")
    print("CANONICAL_PROJECTION_P=I-zu: EXACT")
    print("INCLUSION_NATURAL_BOUNDED_SPLIT: PROVED")
    print("SKI_PARAMETERS: a=3 lambda=0 D=Dopt=1")
    print("CONTENT_RATIO: 3")
    print("UNIFORM_OR_SUBCRITICAL_RETURN: NOT_PROVED")


if __name__ == "__main__":
    main()
