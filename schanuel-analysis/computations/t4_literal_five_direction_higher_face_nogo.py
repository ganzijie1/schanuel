"""Exact type of the five R top-collar K0 directions.

The current four-face completion is a split product complex.  Tensoring it
with any two-term complex deformation retracts integrally to that complex,
so it cannot kill a defect merely by being totalized.  This checker records
the top-collar Smith type and verifies the product contraction on q=1.
"""

from __future__ import annotations

from math import gcd
from functools import reduce

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from crc_wmtt_four_face_totalization import four_face_completion
from t4_consumer_extension_ext_lift import extension_data
from t4_canonical_homology_matched_core import transitions
from t4_literal_consumer_augmentation import repaired_production
from t4_literal_source_mapping_cone_repair import B_TEMPLATE, R_TEMPLATE
from t4_production_conormal_window_embedding import phi_entry


def nonzero_smith(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def top_labels(q: int) -> list[tuple[int, int, int]]:
    top = q + 2
    return [
        (top, 0, 1),
        (top, 0, 2),
        (top, 1, 0),
        (top, 1, 1),
        (top, 1, 2),
    ]


def literal_top_collar(q: int) -> dict[str, object]:
    rows, columns, differential = repaired_production(q, "R")
    labels = top_labels(q)
    top = sp.Matrix(differential)[[rows.index(label) for label in labels], :]

    # The three structural rows vanish.  The colour-zero jet-two row is a
    # primitive pivot, while the colour-one jet-two row leaves content two
    # after that pivot is removed.
    assert top[0, :] == sp.zeros(1, top.cols)
    assert top[2, :] == sp.zeros(1, top.cols)
    assert top[3, :] == sp.zeros(1, top.cols)
    pivot = columns.index((q, 1, 0))
    assert top[1, pivot] == 1
    assert sum(abs(int(value)) for value in top[1, :]) == 1
    remainder = top[4, :] - 2 * top[1, :]
    remainder_values = [abs(int(value)) for value in remainder if value]
    assert remainder_values
    assert reduce(gcd, remainder_values) == 2
    assert nonzero_smith(top) == (1, 2)

    # The top slice is translation invariant.  These are all nonzero entries
    # in the two active rows, independently of q.
    expected_zero_colour = {(q, 1, 0): 1}
    expected_one_colour = {
        **{(q, 1, order): 2 for order in range(5)},
        **{(q, 2, order): 16 for order in (1, 2)},
        **{(q, 3, order): 72 for order in (1, 2)},
    }
    actual_zero_colour = {
        columns[j]: int(top[1, j]) for j in range(top.cols) if top[1, j]
    }
    actual_one_colour = {
        columns[j]: int(top[4, j]) for j in range(top.cols) if top[4, j]
    }
    assert actual_zero_colour == expected_zero_colour
    assert actual_one_colour == expected_one_colour

    return {
        "q": q,
        "five_labels": labels,
        "nonzero_rows": (labels[1], labels[4]),
        "top_boundary_rank": 2,
        "top_boundary_smith": (1, 2),
        "top_cokernel": "Z^3 direct-sum Z/2",
        "three_literal_structural_zero_labels": (labels[0], labels[2], labels[3]),
    }


def translated_template_all_q_contract() -> dict[str, object]:
    """Finite local certificate for the top slice on every q>=1."""
    old_profile = {(mode, order) for mode in range(2) for order in range(3)}
    added_profile = {
        (mode, order)
        for degree, mode, order in B_TEMPLATE + R_TEMPLATE
        if degree == 1
    }
    # Only the degree-one template at shift q-1 can reach source degree q.
    # Spencer completion strictly decreases source degree and adds no top cell.
    profile = old_profile | added_profile
    assert profile == {
        (0, 0), (0, 1), (0, 2), (0, 3), (0, 5),
        (1, 0), (1, 1), (1, 2), (1, 3), (1, 4),
        (2, 1), (2, 2), (3, 1), (3, 2),
    }
    relative_source = [(0, mode, order) for mode, order in sorted(profile)]
    zero_colour = {
        (mode, order): phi_entry((2, 0, 2), label)
        for label, (mode, order) in zip(relative_source, sorted(profile))
        if phi_entry((2, 0, 2), label)
    }
    one_colour = {
        (mode, order): phi_entry((2, 1, 2), label)
        for label, (mode, order) in zip(relative_source, sorted(profile))
        if phi_entry((2, 1, 2), label)
    }
    assert zero_colour == {(1, 0): 1}
    assert one_colour == {
        **{(1, order): 2 for order in range(5)},
        **{(2, order): 16 for order in (1, 2)},
        **{(3, order): 72 for order in (1, 2)},
    }
    return {
        "finite_local_template_offsets": (0, 1),
        "top_profile_independent_of_q": True,
        "spencer_completion_adds_top_degree_cells": False,
        "uniform_top_smith": (1, 2),
    }


def split_kernel_top_collar(q: int) -> dict[str, object]:
    data = extension_data(q, "R")
    rows = data["data"]["rows"]
    labels = top_labels(q)
    m = data["target_rank"]
    inverse_target_basis = data["u0"].inv()
    kernel_coordinates = inverse_target_basis[m:, :]
    kernel_rows = []
    for label in labels:
        coordinate = kernel_coordinates[:, rows.index(label)]
        support = [i for i, value in enumerate(coordinate) if value]
        assert len(support) == 1 and coordinate[support[0], 0] == 1
        kernel_rows.append(support[0])

    coupling = data["coupling"][kernel_rows, :]
    internal = data["r_kernel"][kernel_rows, :]
    restored = coupling.row_join(internal)
    assert nonzero_smith(internal) == (8,)
    assert nonzero_smith(coupling) == (1, 2)
    assert nonzero_smith(restored) == (1, 2)
    return {
        "q": q,
        "K_internal_top_smith": (8,),
        "K_internal_top_cokernel": "Z^4 direct-sum Z/8",
        "core_coupling_top_smith": (1, 2),
        "restored_literal_top_smith": (1, 2),
        "restored_literal_top_cokernel": "Z^3 direct-sum Z/2",
    }


def window_collar_transition(q: int) -> dict[str, object]:
    left = extension_data(q, "R")
    right = extension_data(q + 1, "R")
    for item in (left, right):
        item["data"]["h"] = item["h"]
        item["data"]["j0"] = item["j0"]
    _, target_map, _, _ = transitions(left["data"], right["data"])
    left_rows = left["data"]["rows"]
    right_rows = right["data"]["rows"]
    labels = top_labels(q)
    structural = (labels[0], labels[2], labels[3])
    active = (labels[1], labels[4])
    for label in structural:
        assert target_map[:, left_rows.index(label)] == sp.zeros(target_map.rows, 1)
    for label in active:
        image = target_map[:, left_rows.index(label)]
        expected = sp.eye(len(right_rows))[:, right_rows.index(label)]
        assert image == expected

    # The residual top Z/2 generator is represented modulo two by the
    # colour-one jet-two coordinate.  Its row stays even after moving into
    # the next window, so it remains a nonzero mod-two cokernel coordinate.
    residual_label = labels[4]
    residual_row = right["data"]["d_literal"][right_rows.index(residual_label), :]
    assert residual_row != sp.zeros(1, residual_row.cols)
    assert all(int(value) % 2 == 0 for value in residual_row)
    return {
        "transition": f"q={q}->q={q + 1}",
        "three_structural_classes_map": 0,
        "window_telescope_kills_three_free_classes_by_unit_incidence": True,
        "two_active_jet_rows_move_to_interior_by_identity": True,
        "residual_mod2_coordinate_persists": True,
    }


def sparse(matrix: sp.MatrixBase) -> sp.SparseMatrix:
    return sp.SparseMatrix(matrix)


def product_four_face_contraction() -> dict[str, object]:
    """Verify Tot(K_four-face tensor D_top) retracts to D_top at q=1."""
    rows, _, differential = repaired_production(1, "R")
    labels = top_labels(1)
    d = sparse(sp.Matrix(differential)[[rows.index(label) for label in labels], :])
    d0, d1 = d.rows, d.cols

    dk1, dk2, pi, hk0, hk1, _, _ = four_face_completion()
    dk1, dk2 = sparse(dk1), sparse(dk2)
    pi, hk0, hk1 = sparse(pi), sparse(hk0), sparse(hk1)
    k0, k1, k2 = dk1.rows, dk1.cols, dk2.cols
    i0, i1 = sp.eye(d0), sp.eye(d1)

    total_d1 = sparse(sp.kronecker_product(dk1, i0)).row_join(
        sparse(sp.kronecker_product(sp.eye(k0), d))
    )
    total_d2 = sparse(sp.kronecker_product(dk2, i0)).row_join(
        -sparse(sp.kronecker_product(sp.eye(k1), d))
    ).col_join(
        sp.zeros(k0 * d1, k2 * d0).row_join(
            sparse(sp.kronecker_product(dk1, i1))
        )
    )
    total_d3 = sparse(sp.kronecker_product(sp.eye(k2), d)).col_join(
        sparse(sp.kronecker_product(dk2, i1))
    )
    assert total_d1 * total_d2 == sp.zeros(total_d1.rows, total_d2.cols)
    assert total_d2 * total_d3 == sp.zeros(total_d2.rows, total_d3.cols)

    h0 = sparse(sp.kronecker_product(hk0, i0)).col_join(
        sp.zeros(k0 * d1, k0 * d0)
    )
    h1 = sp.diag(
        sparse(sp.kronecker_product(hk1, i0)),
        sparse(sp.kronecker_product(hk0, i1)),
    )
    h2 = sp.zeros(k2 * d1, k2 * d0).row_join(
        sparse(sp.kronecker_product(hk1, i1))
    )
    ip0 = sparse(sp.kronecker_product(pi, i0))
    ip1 = sp.diag(sp.zeros(k1 * d0), sparse(sp.kronecker_product(pi, i1)))

    assert total_d1 * h0 + ip0 == sp.eye(k0 * d0)
    assert h0 * total_d1 + total_d2 * h1 + ip1 == sp.eye(total_d1.cols)
    assert h1 * total_d2 + total_d3 * h2 == sp.eye(total_d2.cols)
    assert h2 * total_d3 == sp.eye(total_d3.cols)
    return {
        "checked_window": 1,
        "integral_deformation_retract": "Tot(K_four-face tensor D_top) -> D_top",
        "product_incidence_kills_top_cokernel": False,
        "preserved_top_cokernel": "Z^3 direct-sum Z/2",
    }


def main() -> None:
    all_q_contract = translated_template_all_q_contract()
    literal_records = {q: literal_top_collar(q) for q in range(1, 5)}
    split_records = {q: split_kernel_top_collar(q) for q in range(1, 4)}
    window_records = {q: window_collar_transition(q) for q in range(1, 4)}
    product = product_four_face_contraction()
    print({
        "literal_top_collar_q1_to_q4": literal_records,
        "all_q_literal_top_formula": (
            "translated top slice has Smith diag(1,2), hence H0=Z^3+Z/2"
        ),
        "all_q_local_template_certificate": all_q_contract,
        "split_K_regression_q1_to_q3": split_records,
        "split_K_all_q_claimed": False,
        "window_collar_transitions_q1_to_q4": window_records,
        "partial_higher_window_construction": (
            "mapping telescope kills the three transition-zero free classes"
        ),
        "persistent_part_after_window_telescope": "nonzero mod-2 jet-two class",
        "existing_product_four_face_totalization": product,
        "necessary_nonproduct_corner_condition": (
            "hit the transition-persistent residual mod-2 class by odd incidence"
        ),
        "actual_typed_nonproduct_corner_incidence_emitted": False,
        "Schanuel_proved": False,
        "T4_LITERAL_FIVE_DIRECTION_HIGHER_FACE_NOGO": "PASS",
    })


if __name__ == "__main__":
    main()
