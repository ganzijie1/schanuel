"""Audit whether the existing finite packets determine a nonzero actual C_N.

The checker extracts the block decomposition of the literal 144 x 1164
endpoint in its emitted basis.  It also distinguishes the genuine Spencer
return incidence from the endpoint coupling: the former has different source
and target types.  Finally, it exhibits a nonzero evaluation-compatible
boundary coupling with the same P, R and evaluation rows.  This proves that
those public fields do not determine C_N; the missing cancelled-bulk incidence
and its based inclusions/projections are essential inputs.
"""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp

from crc_wmtt_four_face_totalization import four_face_completion
from t4_actual_labelled_multigenerator_four_face import (
    production_conormal_complex,
    signed_total_differential,
    sparse,
)
from t4_actual_evaluation_row_intertwining import evaluation_row
from t4_literal_consumer_augmentation import repaired_production
from t4_production_conormal_window_embedding import (
    forward_closure,
    returned_face_matrix,
    source_labels,
    target_labels,
)


def max_column_l1(matrix: sp.MatrixBase) -> int:
    return max(
        (sum(abs(int(value)) for value in matrix[:, column])
         for column in range(matrix.cols)),
        default=0,
    )


def emitted_endpoint_blocks():
    q = 2
    rows = target_labels(q, ordinary_order=1, colours=1)
    labels, _, (a1, a2, a3) = production_conormal_complex(q, rows)
    d_k1, d_k2, _, _, _, _, _ = four_face_completion()
    kdiff = {1: sparse(d_k1), 2: sparse(d_k2)}
    kdims = [d_k1.rows, d_k1.cols, d_k2.cols]
    adiff = {1: a1, 2: a2, 3: a3}
    adims = [a1.rows, a1.cols, a2.cols, a3.cols]
    endpoint = signed_total_differential(kdiff, adiff, kdims, adims, 1)

    raw_rows = len(rows)
    raw_columns = a1.cols
    p = endpoint[:raw_rows, :raw_columns]
    c = endpoint[:raw_rows, raw_columns:]
    lower_left = endpoint[raw_rows:, :raw_columns]
    r = endpoint[raw_rows:, raw_columns:]
    assert p == a1
    assert c == sp.zeros(c.rows, c.cols)
    assert lower_left == sp.zeros(lower_left.rows, lower_left.cols)
    assert endpoint.shape == (144, 1164)
    return rows, labels, endpoint, p, c, r


def nonzero_compatible_boundary(p, r, lambda_raw):
    """A nonzero C=Y R satisfying lambda_raw C=0, for nonuniqueness only."""
    zero_eval_row = next(i for i in range(lambda_raw.cols) if lambda_raw[0, i] == 0)
    nonzero_r_row = next(i for i in range(r.rows) if r.row(i) != sp.zeros(1, r.cols))
    y = sp.zeros(p.rows, r.rows)
    y[zero_eval_row, nonzero_r_row] = 1
    c = y * r
    assert c != sp.zeros(c.rows, c.cols)
    assert lambda_raw * c == sp.zeros(1, c.cols)
    assert c == p * sp.zeros(p.cols, r.cols) + y * r
    return c, y, zero_eval_row, nonzero_r_row


def infinite_order_compatible_class(p, r, lambda_raw):
    """Build C whose induced ker(R)->coker(P) map is nonzero over Q."""
    zero_r_column = next(
        j for j in range(r.cols) if r[:, j] == sp.zeros(r.rows, 1)
    )
    raw_row = next(
        i
        for i in range(p.rows)
        if lambda_raw[0, i] == 0
        and p.row_join(sp.eye(p.rows)[:, i]).rank() > p.rank()
    )
    c = sp.zeros(p.rows, r.cols)
    c[raw_row, zero_r_column] = 1
    assert lambda_raw * c == sp.zeros(1, c.cols)

    # On the zero R-column every Hom boundary is a P-column.  The selected
    # raw unit vector is outside im_Q(P), so no nonzero integer d can kill it.
    assert r[:, zero_r_column] == sp.zeros(r.rows, 1)
    assert p.row_join(c[:, zero_r_column]).rank() > p.rank()
    return c, raw_row, zero_r_column


def main() -> None:
    schema_path = Path(__file__).with_name("t4_actual_coupling_incidence_schema.json")
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    assert schema["schema"] == "T4ActualPostCommonBulkIncidence/v1"
    assert schema["status"] == "MISSING_REQUIRED_INCIDENCE"
    assert all(value is None for value in schema["required"].values())

    rows, labels, endpoint, p, c_emitted, r = emitted_endpoint_blocks()
    lambda_raw = evaluation_row(rows, 3, 0, 0)
    lambda_ext = sp.zeros(1, r.rows)
    assert lambda_raw * c_emitted + lambda_ext * r == sp.zeros(1, r.cols)

    c_boundary, y_boundary, zero_eval_row, r_row = nonzero_compatible_boundary(
        p, r, lambda_raw
    )
    # Its Hom-complex class is integrally zero, so the exact minimum positive
    # annihilator is one.  The displayed solution has both entrywise and
    # induced-column l1 norm one.
    assert sum(abs(int(value)) for value in y_boundary) == 1
    assert max_column_l1(y_boundary) == 1

    c_infinite, infinite_raw_row, zero_r_column = infinite_order_compatible_class(
        p, r, lambda_raw
    )

    left = set(source_labels(1, modes=2, orders=3))
    right = set(source_labels(2, modes=2, orders=3))
    added = right - left
    collar = forward_closure(added, right)
    cancellable_common = left - collar
    assert cancellable_common
    returned, returned_rows, returned_columns = returned_face_matrix(added, left)
    assert any(value != 0 for value in returned)
    # This is a map between production source-label modules, whereas C has
    # actual raw target rows and totalized extension columns.
    assert returned.shape != c_emitted.shape

    literal_missing = {}
    for face in ("B", "R"):
        _, literal_columns, _ = repaired_production(2, face)
        absent = sorted(set(literal_columns) - set(labels))
        assert len(absent) == 38
        literal_missing[face] = len(absent)

    missing_incidence_fields = (
        "surviving_T0_and_T1_based_labels_after_common_bulk_cancellation",
        "coordinate_inclusions_i_raw_i_E_and_projections_p_raw_p_E",
        "complete_differential_incidence_including_recursive_lower_order_lift_coefficients",
        "chain_comparison_for_the_38_high_mode_or_high_order_literal_labels",
        "extension_evaluation_row_and_source_augmentation_in_the_same_cancelled_basis",
        "adjacent_degree_differentials_needed_to_test_the_Hom_cocycle_and_Hasse_homology",
    )

    print({
        "emitted_actual_endpoint_shape": endpoint.shape,
        "emitted_block_shapes_P_C_R": (p.shape, c_emitted.shape, r.shape),
        "emitted_actual_C_nonzero": False,
        "emitted_C_Hom_class": "0",
        "emitted_C_induced_on_surviving_Hasse_homology": "zero",
        "emitted_C_evaluation_constraint": True,
        "emitted_C_minimum_positive_killing_exponent": 1,
        "emitted_C_solution_l1": 0,
        "nonzero_completion_is_actual_claimed": False,
        "nonzero_compatible_completion": {
            "C_shape": c_boundary.shape,
            "C_nonzero": True,
            "Hom_class": "0 because C=Y*R",
            "induced_on_surviving_Hasse_homology": "zero",
            "evaluation_constraint": True,
            "minimum_positive_killing_exponent": 1,
            "solution_entrywise_l1": 1,
            "solution_max_column_l1": 1,
            "zero_evaluation_raw_row": rows[zero_eval_row],
            "selected_extension_target_row": r_row,
        },
        "infinite_order_compatible_completion": {
            "C_shape": c_infinite.shape,
            "C_nonzero": True,
            "Hom_class": "infinite order",
            "induced_on_surviving_endpoint_homology": "nonzero over Q",
            "evaluation_constraint": True,
            "positive_killing_exponent_exists": False,
            "raw_cokernel_row": rows[infinite_raw_row],
            "zero_R_source_column": zero_r_column,
            "actual_completion_claimed": False,
        },
        "why_nonunique": (
            "P, R and evaluation admit C=0, a nonzero boundary, and an "
            "evaluation-compatible infinite-order Hom class"
        ),
        "spencer_return_shape": returned.shape,
        "spencer_return_nonzero": True,
        "spencer_return_domain_labels": len(returned_columns),
        "spencer_return_codomain_labels": len(returned_rows),
        "spencer_return_is_endpoint_C": False,
        "literal_labels_absent_from_actual": literal_missing,
        "missing_incidence_fields": missing_incidence_fields,
        "machine_readable_incidence_schema": schema_path.name,
        "incidence_schema_complete": False,
        "actual_nonzero_C_uniquely_determined": False,
        "T4_ACTUAL_COUPLING_EXTRACTION_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
