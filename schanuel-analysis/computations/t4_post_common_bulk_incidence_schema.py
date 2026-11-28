"""Generate every typed incidence available before common-bulk cancellation.

This checker deliberately stops at the first missing typed comparison.  It
does not identify the split endpoint with the requested post-cancellation
endpoint and never inserts C=0 or C=Y*R as a replacement coupling.
"""

from __future__ import annotations

import hashlib
import json

import sympy as sp

from crc_wmtt_four_face_totalization import four_face_completion
from t4_actual_labelled_multigenerator_four_face import (
    ROLES_1,
    ROLES_2,
    production_conormal_complex,
    signed_total_differential,
    sparse,
    total_components,
)
from t4_actual_evaluation_row_intertwining import evaluation_row
from t4_combined_br_chain_comparison import (
    COMMON_DENOMINATOR,
    assert_naturality as assert_combined_naturality,
    b_comparison as combined_b_comparison,
    denominator as comparison_denominator,
    r_comparison_with_halo as combined_r_comparison,
)
from t4_literal_consumer_augmentation import repaired_production
from t4_literal_r_actual_role_chain_comparison import (
    certificate as r_comparison_certificate,
    full_endpoint_q2_certificate as r_full_endpoint_certificate,
    strict_window_naturality_obstruction as r_naturality_obstruction,
)
from t4_production_conormal_window_embedding import (
    forward_closure,
    source_labels,
    target_labels,
)


def digest(value) -> str:
    payload = json.dumps(value, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def sparse_records(matrix: sp.MatrixBase):
    return [
        (int(row), int(column), int(value))
        for (row, column), value in sorted(sparse(matrix).todok().items())
    ]


def four_face_labels():
    window = tuple((m, j) for m in range(2) for j in range(2))
    channels = ("multiplier", "jet")
    k0 = [("constant", None)] + [
        (channel, cell) for channel in channels for cell in window
    ]
    k1 = [(channel, cell) for channel in channels for cell in window] + [
        ("lower", "multiplier", (0, 0)),
        ("lower", "multiplier", (0, 1)),
        ("lower", "jet", (0, 0)),
        ("lower", "jet", (1, 0)),
    ]
    k2 = [
        ("upper", "multiplier", (1, 0)),
        ("upper", "multiplier", (1, 1)),
        ("upper", "jet", (0, 1)),
        ("upper", "jet", (1, 1)),
    ]
    return (k0, k1, k2)


def total_labels(klabels, alabels, degree):
    result = []
    kdims = [len(labels) for labels in klabels]
    adims = [len(labels) for labels in alabels]
    for i, j in total_components(kdims, adims, degree):
        result.extend((i, klabel, j, alabel) for klabel in klabels[i] for alabel in alabels[j])
    return result


def main() -> None:
    q_left, q_right = 1, 2
    rows = target_labels(q_right, ordinary_order=1, colours=1)
    production_labels, _, (a1, a2, a3) = production_conormal_complex(q_right, rows)
    assert production_labels == source_labels(q_right, modes=2, orders=3)

    k1, k2, _, _, _, _, _ = four_face_completion()
    klabels = four_face_labels()
    assert [len(labels) for labels in klabels] == [k1.rows, k1.cols, k2.cols]
    alabels = (
        list(rows),
        [(label, role) for label in production_labels for role in ROLES_1],
        [(label, role) for label in production_labels for role in ROLES_2],
        [(label, "top_syzygy") for label in production_labels],
    )
    adiff = {1: a1, 2: a2, 3: a3}
    kdiff = {1: sparse(k1), 2: sparse(k2)}
    kdims = [len(labels) for labels in klabels]
    adims = [len(labels) for labels in alabels]
    totals = [total_labels(klabels, alabels, degree) for degree in range(6)]
    differentials = {
        degree: signed_total_differential(kdiff, adiff, kdims, adims, degree)
        for degree in range(1, 6)
    }
    for degree, matrix in differentials.items():
        assert matrix.shape == (len(totals[degree - 1]), len(totals[degree]))
    for degree in range(2, 6):
        assert (differentials[degree - 1] * differentials[degree]).nnz() == 0

    # These coordinate cuts are generated in the actual split endpoint basis.
    # They are useful typed upstream data, but are not post-cancellation maps.
    t0_raw = [index for index, label in enumerate(totals[0]) if label[1] == ("constant", None)]
    t0_ext = [index for index in range(len(totals[0])) if index not in set(t0_raw)]
    t1_raw = [
        index for index, label in enumerate(totals[1])
        if label[0] == 0 and label[1] == ("constant", None)
    ]
    t1_ext = [index for index in range(len(totals[1])) if index not in set(t1_raw)]
    assert [len(t0_raw), len(t0_ext), len(t1_raw), len(t1_ext)] == [16, 128, 108, 1056]
    d1 = differentials[1]
    p = d1.extract(t0_raw, t1_raw)
    split_c = d1.extract(t0_raw, t1_ext)
    r = d1.extract(t0_ext, t1_ext)
    assert p == a1 and split_c.nnz() == 0 and r.shape == (128, 1056)
    lambda_raw = evaluation_row(rows, 3, 0, 0)
    lambda_total = sp.zeros(1, len(totals[0]))
    lambda_total[:, : len(t0_raw)] = lambda_raw
    source_augmentation = lambda_total * d1
    assert lambda_total[:, len(t0_raw) :] == sp.zeros(1, len(t0_ext))

    left = set(source_labels(q_left, modes=2, orders=3))
    right = set(production_labels)
    added = right - left
    collar = forward_closure(added, right)
    cancellable_common = left - collar
    assert [len(added), len(collar), len(cancellable_common)] == [6, 12, 6]

    missing_by_face = {}
    tail_rows_by_face = {}
    for face in ("B", "R"):
        literal_rows, literal_columns, _ = repaired_production(q_right, face)
        missing = sorted(set(literal_columns) - right)
        tail = [label for label in literal_rows if label not in set(rows)]
        assert len(missing) == 38
        missing_by_face[face] = missing
        tail_rows_by_face[face] = tail
    assert missing_by_face["B"] == missing_by_face["R"]

    # R now has a rational typed comparison.  Recheck its low-memory window
    # regression and its literal embedding in the full q=2 endpoint here.
    r_regression = {q: r_comparison_certificate(q) for q in range(1, 7)}
    assert r_regression[2]["added_literal_source_labels"] == 38
    assert r_regression[2]["tail_target_rows"] == 14
    assert all(record["cleared_chain_identity_factor"] == 3 for record in r_regression.values())
    r_full = r_full_endpoint_certificate()
    assert r_full["actual_endpoint_shape"] == (144, 1164)
    r_naturality = r_naturality_obstruction()
    assert r_naturality == {
        "strict_naive_truncation_natural": False,
        "witness_label": (4, 0, 0),
        "left_constant_coefficient": 0,
        "right_constant_coefficient": 81,
        "minimal_target_boundary_cells_per_window": 1,
    }

    # The combined comparison closes the rational typed and reduced-window
    # naturality layer.  Its cleared maps are controlled isogenies, not based
    # isomorphisms: every nonzero target entry is divisible by the clearance.
    combined = {}
    for face, constructor in (
        ("B", combined_b_comparison),
        ("R", combined_r_comparison),
    ):
        left, right_ = constructor(q_left), constructor(q_right)
        assert_combined_naturality(left, right_, face)
        assert comparison_denominator(left["j1"]) == 3
        assert comparison_denominator(right_["j1"]) == 3
        cleared_j0 = COMMON_DENOMINATOR * right_["j0"]
        assert not any(abs(int(value)) == 1 for value in cleared_j0)
        combined[face] = {
            "q1_to_q2_reduced_window_natural": True,
            "minimal_chain_killing_exponent": 3,
            "cleared_target_unit_pivots": 0,
        }

    # Required comparison contract.  J1 and J0 must be based sparse maps and
    # satisfy this identity before a cancellation algorithm may emit bases.
    contract = {
        "J1_domain": "literal repaired T1 labels, including all 38 absent production labels",
        "J1_codomain": "actual role-labelled resolution/four-face T1 cells",
        "J0_domain": "literal repaired target rows, including face-dependent tail rows",
        "J0_codomain": "actual role-labelled resolution/four-face T0 cells",
        "required_chain_identity": "d_actual * J1 = J0 * d_literal",
        "required_basis_data": "integer sparse entries plus explicit ordered domain/codomain labels",
        "required_augmentation_identity": "lambda_actual * J0 = lambda_literal",
        "required_adjacency_identity": "comparisons for q_left and q_right commute with window inclusion",
    }

    output = {
        "schema": "T4PostCommonBulkIncidence/v4",
        "status": "BLOCKED_AT_INTEGRAL_COMMON_BULK_CANCELLATION",
        "generated_upstream": {
            "production_target_labels": len(rows),
            "production_source_labels": len(production_labels),
            "four_face_ranks_K0_K1_K2": kdims,
            "conormal_ranks_A0_A1_A2_A3": adims,
            "total_ranks_T0_to_T5": [len(labels) for labels in totals],
            "total_label_sha256": [digest(labels) for labels in totals],
            "differential_shapes_d1_to_d5": [differentials[d].shape for d in range(1, 6)],
            "differential_nnz_d1_to_d5": [differentials[d].nnz() for d in range(1, 6)],
            "differential_sparse_sha256": [
                digest(sparse_records(differentials[d])) for d in range(1, 6)
            ],
            "split_coordinate_maps": {
                "i_raw_T0_and_p_raw_T0": "indices 0..15",
                "i_E_T0_and_p_E_T0": "indices 16..143",
                "i_raw_T1_and_p_raw_T1": "indices 0..107",
                "i_E_T1_and_p_E_T1": "indices 108..1163",
            },
            "split_blocks_P_C_R": [p.shape, split_c.shape, r.shape],
            "split_C_is_zero_but_not_substituted": True,
            "pre_cancellation_evaluation": {
                "lambda_raw_sparse": sparse_records(lambda_raw),
                "lambda_extension_zero": True,
                "source_augmentation_nnz": sparse(source_augmentation).nnz(),
                "source_augmentation_sha256": digest(sparse_records(source_augmentation)),
            },
            "added_labels": sorted(added),
            "forward_collar_labels": sorted(collar),
            "cancellable_common_labels": sorted(cancellable_common),
        },
        "first_ungenerated_post_cancellation_field": "surviving_T0_and_T1_based_labels",
        "reason": "the combined B/R comparison is rationally typed and reduced-window natural after the one-cell R halo, with minimal killing exponent 3; after clearing denominators its target maps have no unit pivots, so they define controlled-isogeny mapping cones but not a based integral Cone(id) cancellation",
        "literal_missing_labels_per_face": 38,
        "literal_missing_labels_sha256": digest(missing_by_face["B"]),
        "literal_tail_target_rows": {face: len(rows_) for face, rows_ in tail_rows_by_face.items()},
        "B_comparison_refinement": {
            "rational_typed_comparison": True,
            "denominator": 6,
            "adjacent_natural": True,
            "integral_primitive_comparison": False,
            "obstruction": "actual raw boundaries vanish mod 3, literal (0,0,0) evaluates to 1 mod 3",
            "checker": "t4_literal_b_chain_comparison.py",
        },
        "R_comparison_refinement": {
            "rational_typed_comparison": True,
            "optimal_denominator": 3,
            "full_q2_endpoint_embedding": r_full,
            "regression_q_1_to_6": r_regression,
            "source_formula_shift_equivariant_and_window_independent": True,
            "strict_naive_window_natural": False,
            "naturality_obstruction": r_naturality,
            "minimal_repair": "one additional actual top target cell (q+2,0,0) per window; a controlled contractible pair is needed if homology preservation is imposed",
            "checker": "t4_literal_r_actual_role_chain_comparison.py",
        },
        "combined_comparison_refinement": {
            "faces": combined,
            "R_top_target_halo_cells_per_window": 1,
            "requested_common_clearance": COMMON_DENOMINATOR,
            "requested_clearance_is_minimal": False,
            "minimal_combined_killing_exponent": 3,
            "controlled_isogeny_mapping_cones_emitted": True,
            "integral_common_bulk_cancellation_executable": False,
            "checker": "t4_combined_br_chain_comparison.py",
        },
        "comparison_interface_contract": contract,
        "forbidden_substitutions_used": False,
        "C_post_common_bulk_computed": False,
        "T4_POST_COMMON_BULK_INCIDENCE_SCHEMA": "PASS",
    }
    print(output)


if __name__ == "__main__":
    main()
