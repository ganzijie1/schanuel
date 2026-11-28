"""Constant-line certificate inside the 144 x 1164 actual T4 endpoint.

This checker deliberately does not recompute the large Smith form.  The
four-face differential contains a visible 128-dimensional unit block.  Its
integral Schur complement is the 16 x 108 conormal endpoint, so all Smith,
kernel, preimage and determinantal-divisor assertions reduce exactly to
small matrices.
"""

from __future__ import annotations

from math import prod

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from crc_wmtt_four_face_totalization import four_face_completion
from t4_actual_labelled_multigenerator_four_face import (
    production_conormal_complex,
    signed_total_differential,
)
from t4_production_conormal_window_embedding import target_labels


def nonzero_smith_factors(matrix: sp.MatrixBase) -> list[int]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    ]


def main() -> None:
    rows = target_labels(2, ordinary_order=1, colours=1)
    labels, phi, (a1, a2, a3) = production_conormal_complex(2, rows)
    d_k1, d_k2, *_ = four_face_completion()
    kdims = [d_k1.rows, d_k1.cols, d_k2.cols]
    adims = [a1.rows, a1.cols, a2.cols, a3.cols]
    endpoint = signed_total_differential(
        {1: sp.SparseMatrix(d_k1), 2: sp.SparseMatrix(d_k2)},
        {1: a1, 2: a2, 3: a3},
        kdims,
        adims,
        1,
    )
    assert endpoint.shape == (144, 1164)

    # Degree one is (K0 tensor A1) direct-sum (K1 tensor A0).  The endpoint
    # therefore has this literal block form, not merely an isomorphic model.
    block_form = sp.kronecker_product(sp.eye(9), a1).row_join(
        sp.kronecker_product(d_k1, sp.eye(16))
    )
    assert endpoint == block_form

    # The constant row of K0 is untouched by d_K.  The other eight rows have
    # distinct unit pivots.  Eliminating their 8*16 copies leaves precisely a1
    # as the integral Schur complement.
    assert d_k1[0, :] == sp.zeros(1, d_k1.cols)
    pivot_columns = [
        next(column for column in range(d_k1.cols) if d_k1[row, column] == 1)
        for row in range(1, d_k1.rows)
    ]
    assert len(set(pivot_columns)) == 8
    assert d_k1[1:, pivot_columns] == sp.eye(8)
    unit_rank = 8 * len(rows)

    constant_index = rows.index((0, 0, 0))
    e = sp.zeros(len(rows), 1)
    e[constant_index, 0] = 1
    E = sp.zeros(endpoint.rows, 1)
    E[constant_index, 0] = 1  # constant K coordinate is the first A0 block

    # The two free quotient directions are the two missing top ordinary jets.
    # Both annihilate e, so the free rank two is no obstruction to C=Z*E.
    left_kernel = a1.T.nullspace()
    expected_free_rows = [rows.index((3, 0, 0)), rows.index((3, 1, 0))]
    assert len(left_kernel) == 2
    assert [list(vector) for vector in left_kernel] == [
        list(sp.eye(len(rows))[:, index]) for index in expected_free_rows
    ]
    assert all((vector.T * e)[0] == 0 for vector in left_kernel)
    assert a1.row_join(e).rank() == a1.rank() == 14

    # An integral production preimage of e.  Since the first conormal role is
    # multiplication by 3, the corresponding six role columns give 3E.
    x = sp.zeros(len(labels), 1)
    for index, coefficient in enumerate((1, 2, -3, 0, -2, 2)):
        x[index, 0] = coefficient
    assert phi * x == e
    z = sp.zeros(endpoint.cols, 1)
    for label_index, coefficient in enumerate(x):
        z[6 * label_index, 0] = coefficient
    assert endpoint * z == 3 * E

    # The constant coordinate modulo 3 kills every endpoint column: a1 is
    # entrywise divisible by 3 and d_K never reaches the constant K row.
    # Hence E is not a boundary, while 3E is.  This proves
    # im(endpoint) intersect Z*E = 3 Z*E exactly.
    consumer = sp.zeros(1, endpoint.rows)
    consumer[0, constant_index] = 1
    assert all(int(value) % 3 == 0 for value in consumer * endpoint)
    assert int((consumer * E)[0]) % 3 == 1

    # Small Smith forms plus the visible unit Schur block recover both large
    # determinantal divisors without a second 144 x 1164 Smith computation.
    deleted_a1 = a1[[row for row in range(a1.rows) if row != constant_index], :]
    factors_a = nonzero_smith_factors(a1)
    factors_b = nonzero_smith_factors(deleted_a1)
    assert factors_a == [3] * 13 + [6]
    assert factors_b == [3] * 12 + [6]
    full_factors = [1] * unit_rank + factors_a
    deleted_full_factors = [1] * unit_rank + factors_b
    assert len(full_factors) == 142
    assert len(deleted_full_factors) == 141
    delta_a = prod(full_factors)
    delta_b = prod(deleted_full_factors)
    assert (delta_a, delta_b, delta_a // delta_b) == (
        2 * 3**14,
        2 * 3**13,
        3,
    )

    # Exact rational kernel/preimage ranks.  Deleting the constant row imposes
    # the condition endpoint(source) in Q*E.
    source_rank = endpoint.cols
    endpoint_rank = unit_rank + a1.rank()
    deleted_rank = unit_rank + deleted_a1.rank()
    kernel_rank = source_rank - endpoint_rank
    constant_preimage_rank = source_rank - deleted_rank
    assert (endpoint_rank, deleted_rank) == (142, 141)
    assert (kernel_rank, constant_preimage_rank) == (1022, 1023)
    assert constant_preimage_rank - kernel_rank == 1

    # Audit the old order-three representative v.  Its consumer is exactly
    # the constant-coordinate consumer above, but [v] != [E]: projection to
    # the constant K block sends every boundary into 3 Z^16, whereas v-E has
    # a coordinate equal to one modulo 3.
    v = sp.zeros(endpoint.rows, 1)
    v[: len(rows), 0] = phi[:, 0]
    assert endpoint[:, 0] == 3 * v
    old_witness_row = next(
        row for row in range(len(rows)) if int(v[row, 0]) % 3
    )
    assert old_witness_row == constant_index
    assert int((consumer * v)[0]) % 3 == 1
    difference = v[: len(rows), :] - e
    assert any(int(value) % 3 for value in difference)
    assert all(int(value) % 3 == 0 for value in a1)

    print(
        {
            "endpoint_shape": endpoint.shape,
            "primitive_constant_label": rows[constant_index],
            "visible_unit_schur_rank": unit_rank,
            "schur_complement_shape": a1.shape,
            "endpoint_rank": endpoint_rank,
            "kernel_rank": kernel_rank,
            "constant_preimage_rank": constant_preimage_rank,
            "rank_one_preimage_quotient": True,
            "constant_image_ideal": "3Z",
            "oriented_generator_image": 3,
            "delta_full": delta_a,
            "delta_without_constant": delta_b,
            "determinantal_ratio": delta_a // delta_b,
            "constant_consumer_mod_3": True,
            "old_consumer_is_constant_consumer": True,
            "old_torsion_class_equals_constant_class": False,
            "minimal_repair": "replace v by E and its one-column lift by z",
            "large_smith_recomputed": False,
            "gate_i_closed": False,
        }
    )
    print("T4_ACTUAL_CONSTANT_RANKONE_CERTIFICATE=PASS")


if __name__ == "__main__":
    main()
