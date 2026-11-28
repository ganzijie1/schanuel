#!/usr/bin/env python3
"""Exact finite group-ring and character tests for the q=2 active window."""

from itertools import product
from math import gcd
from pathlib import Path

import sympy as sp

from check_commonroy_q2_typed_mixed_corner_closure import build_corner
from check_commonroy_q2_quotient_stabilization import (
    flint_matrix,
    integral_kernel,
    smith_factors,
)
from check_commonroy_q2_mod4_divided_gluing_metric import glue


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "COMMONROY-Q2-FINITE-GROUP-RING-CHARACTER-LINE-AUDIT.md"


def integer_matrix(matrix):
    return sp.Matrix(
        matrix.nrows(), matrix.ncols(), lambda i, j: int(matrix[i, j])
    )


def local_add(left, right):
    return ((left[0] + right[0]) % 4, (left[1] + right[1]) % 4)


def gaussian_character(label, endpoint):
    p, q = label
    u, v = endpoint
    return sp.I ** ((p * u + q * v) % 4)


def parity_sign(value):
    return 1 if value % 2 == 0 else -1


def main():
    # The admissible endpoint is an actual order-eight abelian group.
    local_group = sorted({
        (u, v) for u in range(4) for v in range(4) if (u - v) % 2 == 0
    })
    assert len(local_group) == 8
    assert all(local_add(g, h) in local_group for g in local_group for h in local_group)
    orders = []
    for element in local_group:
        value = (0, 0)
        for order in range(1, 5):
            value = local_add(value, element)
            if value == (0, 0):
                orders.append(order)
                break
    assert sorted(orders) == [1, 2, 2, 2, 4, 4, 4, 4]

    # Restrictions of Z/4 x Z/4 characters, modulo the annihilator (2,2).
    character_labels = [(p, q) for p in range(4) for q in range(2)]
    character_table = sp.Matrix([
        [gaussian_character(label, endpoint) for label in character_labels]
        for endpoint in local_group
    ])
    assert character_table.conjugate().T * character_table == 8 * sp.eye(8)
    assert sp.simplify(
        character_table.det().conjugate() * character_table.det()
    ) == 8**8

    # Pullback through the exact local gluing map gives the two active Walsh
    # characters.  They are represented by (1,1) and (3,1).
    transversal = [(x, y) for x in (0, 1) for y in range(4)]
    selected_labels = [(1, 1), (3, 1)]
    selected_indices = [character_labels.index(label) for label in selected_labels]
    for x, y in transversal:
        endpoint = glue((x, y))
        values = [gaussian_character(label, endpoint) for label in selected_labels]
        assert values == [parity_sign(x), parity_sign(y)]
    for index in selected_indices:
        column = character_table[:, index]
        assert set(column) == {-1, 1}
        assert sum(column) == 0

    # Actual regular group action: every selected column is a nontrivial
    # character eigenline, while the common fixed space in their span is zero.
    for endpoint in local_group:
        inverse = ((-endpoint[0]) % 4, (-endpoint[1]) % 4)
        translation = sp.zeros(8)
        for source, value in enumerate(local_group):
            target_value = local_add(endpoint, value)
            translation[local_group.index(target_value), source] = 1
        for label, index in zip(selected_labels, selected_indices):
            column = character_table[:, index]
            eigenvalue = gaussian_character(label, inverse)
            assert translation * column == eigenvalue * column
    assert all(label != (0, 0) for label in selected_labels)

    # Fivefold character family, handled by tensor factorization only.
    blocks = 5
    group_order = len(local_group) ** blocks
    character_count = len(character_labels) ** blocks
    assert group_order == character_count == 32768
    active_characters = []
    trivial_label = (0, 0)
    for block in range(blocks):
        for selected in selected_labels:
            labels = [trivial_label] * blocks
            labels[block] = selected
            active_characters.append(tuple(labels))
    assert len(set(active_characters)) == 10

    # The bilinear evaluation sum detects inverse characters.  Since the ten
    # active characters have order two, each is detected by its same label.
    bilinear_table = character_table.T * character_table
    nonzero_evaluations = {}
    for target in product(character_labels, repeat=blocks):
        evaluation = []
        for column, active in enumerate(active_characters):
            value = 1
            for block in range(blocks):
                active_index = character_labels.index(active[block])
                target_index = character_labels.index(target[block])
                value *= bilinear_table[active_index, target_index]
                if value == 0:
                    break
            evaluation.append(value)
        if any(evaluation):
            nonzero_evaluations[target] = evaluation
    selected_evaluation = sp.Matrix([
        nonzero_evaluations[active] for active in active_characters
    ])
    assert selected_evaluation.rank() == 10
    assert len(nonzero_evaluations) == 10
    assert sorted(
        abs(int(selected_evaluation[row, column]))
        for row in range(10)
        for column in range(10)
        if selected_evaluation[row, column]
    ) == [group_order] * 10

    # Build the CommonRoy active coefficient map R without large period matrices.
    maps, lowering, _, _, corners, _, _ = build_corner()
    f0 = maps[0].col_join(corners[0])
    retained_rows = [row for row in range(f0.rows) if row not in (16, 17, 18)]
    correction = f0[retained_rows, :]
    hnf_raw, _ = flint_matrix(correction).hnf(transform=True)
    hnf = integer_matrix(hnf_raw)
    nonzero = [
        row for row in range(hnf.rows)
        if any(hnf[row, column] for column in range(hnf.cols))
    ]
    row_basis = hnf[nonzero, :]
    assert row_basis.shape == (10, 12)
    assert smith_factors(row_basis) == (1,) * 10

    false_kernel = integral_kernel(correction)
    assert row_basis * false_kernel == sp.zeros(10, 2)
    # The omitted 32758 rows are exactly zero by tensor orthogonality, so this
    # 10 x 10 matrix stores every nonzero row of the full 32768-test operator.
    all_test_map = selected_evaluation * row_basis
    assert all_test_map.rank() == 10
    assert all_test_map * false_kernel == sp.zeros(10, 2)
    all_test_kernel = integral_kernel(all_test_map)
    assert all_test_kernel.row_join(false_kernel).rank() == 2
    assert smith_factors(all_test_kernel) == smith_factors(false_kernel) == (1, 1)

    # The ten selected character evaluations already have exactly the same
    # kernel; all other finite characters vanish on this active group-ring band.
    selected_test_map = selected_evaluation * row_basis
    assert selected_test_map == group_order * row_basis
    assert integral_kernel(selected_test_map).row_join(false_kernel).rank() == 2

    # Integral-measure interface: one integral group-ring coefficient function
    # mu_x = sum_j (Rx)_j chi_j serves every finite character simultaneously.
    # Its unnormalized evaluations are integral; normalized coefficients cost N.
    assert all(value.q == 1 for value in row_basis)
    assert group_order == 2**15
    assert sp.Rational(1, group_order).q == group_order
    rank_one_character_projection_denominator = group_order
    # Entry numerators of the ten-line projector depend only on g-h and equal
    # the sum of the two selected local characters over all five blocks.
    local_kernel_values = []
    for endpoint in local_group:
        local_kernel_values.append(sum(
            gaussian_character(label, endpoint) for label in selected_labels
        ))
    numerator_content = 0
    for differences in product(range(8), repeat=blocks):
        numerator = int(sum(local_kernel_values[index] for index in differences))
        numerator_content = gcd(numerator_content, abs(numerator))
    assert numerator_content == 2
    active_projection_denominator = group_order // numerator_content
    assert rank_one_character_projection_denominator == 32768
    assert active_projection_denominator == 16384

    # Descent equals pairing with the same defining character kernel.  Galois
    # conjugation fixes these order-two active characters pointwise.
    for label in selected_labels:
        values = [gaussian_character(label, endpoint) for endpoint in local_group]
        assert values == [sp.conjugate(value) for value in values]

    # Lowering remains zero modulo two on active group-ring coefficients.
    pivots = list(row_basis.rref()[1])
    window_lowering = (
        (row_basis * lowering)[:, pivots] * row_basis[:, pivots].inv()
    )
    assert window_lowering * row_basis == row_basis * lowering
    assert all(int(value) % 2 == 0 for value in window_lowering)

    body = REPORT.read_text(encoding="utf-8")
    for token in (
        "FINITE ENDPOINT GROUP                                    (Z/4 x Z/2)^5",
        "ONE INTEGRAL GROUP-RING ELEMENT FOR ALL FINITE TWISTS    CLOSED FINITELY",
        "ALL-FINITE-CHARACTER COMMON KERNEL                       rank 2 EXACT",
        "TEN ACTIVE CHARACTERS ALREADY SUFFICE                    YES",
        "DESCENT = PAIRING WITH DEFINING FINITE CHARACTER         CLOSED FINITELY",
        "ACTIVE CENTRAL FIXED LINE                                ABSENT",
        "RANK-ONE CHARACTER PROJECTION DENOMINATOR                32768",
        "ANALYTIC CHARACTER LIFT / RALLIS / LOG LABELS            OPEN",
        "UNIFORM q,N / G1 / SCHANUEL                              OPEN",
    ):
        assert token in body, token

    print({
        "finite_endpoint_group_order": group_order,
        "finite_character_count": character_count,
        "active_character_count": len(active_characters),
        "integral_group_ring_interpolation": True,
        "all_finite_test_rank": all_test_map.rank(),
        "all_finite_test_kernel_rank": all_test_kernel.cols,
        "kernel_equals_false_kernel": True,
        "selected_tests_suffice": True,
        "active_fixed_subspace_dimension": 0,
        "stable_character_lines": 10,
        "rank_one_projection_denominator": rank_one_character_projection_denominator,
        "active_projection_denominator": active_projection_denominator,
        "finite_same_kernel_descent_pairing": True,
        "analytic_character_lift_or_rallis": False,
        "uniform_or_g1_or_schanuel": False,
    })


if __name__ == "__main__":
    main()
