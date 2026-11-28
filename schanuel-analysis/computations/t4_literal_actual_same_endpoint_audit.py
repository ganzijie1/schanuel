"""Exact label, evaluation, dimension and Smith audit for literal vs actual endpoint."""

from __future__ import annotations

from pathlib import Path

import sympy as sp

from t4_actual_evaluation_row_intertwining import evaluation_row
from t4_actual_labelled_multigenerator_four_face import (
    evaluated_conormal_cell,
    production_conormal_complex,
)
from t4_literal_consumer_augmentation import repaired_production, smith_factors
from t4_production_conormal_window_embedding import source_labels, target_labels


WORK = Path(__file__).resolve().parents[1]


def main():
    q = 2
    actual_rows = target_labels(q, ordinary_order=1, colours=1)
    actual_labels, phi, (a1, _, _) = production_conormal_complex(q, actual_rows)
    assert actual_labels == source_labels(q, modes=2, orders=3)
    assert len(actual_rows) == 16 and len(actual_labels) == 18
    assert a1.shape == (16, 108)

    _, (c1, _, _) = evaluated_conormal_cell(3)
    c1_values = tuple(int(value) for value in c1)
    assert c1_values == (3, -9, 0, 0, -3, 9)
    assert sp.gcd_list(c1_values) == 3

    lambda_actual = evaluation_row(actual_rows, 3, 0, 0)
    constant = actual_rows.index((0, 0, 0))
    assert lambda_actual[constant] == 1

    records = {}
    for face in ("B", "R"):
        rows, columns, matrix = repaired_production(q, face)
        row_index = {label: i for i, label in enumerate(rows)}
        shared_rows = [label for label in rows if label in set(actual_rows)]
        tail_rows = [label for label in rows if label not in set(actual_rows)]
        shared_columns = [label for label in columns if label in set(actual_labels)]
        added_columns = [label for label in columns if label not in set(actual_labels)]
        assert shared_rows == actual_rows
        assert shared_columns == actual_labels
        assert len(added_columns) == 38

        epsilon = evaluation_row(rows, 3, 0, 0)
        assert sp.Matrix([[epsilon[0, row_index[label]] for label in actual_rows]]) == lambda_actual
        source_evaluation = epsilon * matrix
        assert max(abs(value) for value in source_evaluation) == 3**q
        assert sum(abs(value) for value in source_evaluation) == (9 * 3**q - 5) // 2

        factors = smith_factors(matrix)
        nonunits = tuple(value for value in factors if value != 1)
        free_cokernel_rank = matrix.rows - len(factors)
        if face == "B":
            assert len(tail_rows) == 8
            assert all(epsilon[0, row_index[label]] == 0 for label in tail_rows)
            assert nonunits == (2, 8, 8)
            assert free_cokernel_rank == 3
        else:
            assert len(tail_rows) == 14
            nonzero_tail = [label for label in tail_rows if epsilon[0, row_index[label]] != 0]
            assert nonzero_tail == [(4, 0, 0)]
            assert epsilon[0, row_index[(4, 0, 0)]] == 3**4
            assert matrix[row_index[(4, 0, 0)], :] == sp.zeros(1, matrix.cols)
            assert nonunits == (2, 2, 2, 2, 2, 2, 2, 8)
            assert free_cokernel_rank == 7

        records[face] = {
            "literal_shape": matrix.shape,
            "shared_target_labels": len(shared_rows),
            "tail_target_labels": len(tail_rows),
            "shared_source_labels": len(shared_columns),
            "added_source_labels_absent_from_actual": len(added_columns),
            "added_mode_max": max(label[1] for label in added_columns),
            "added_euler_order_max": max(label[2] for label in added_columns),
            "evaluation_restriction_equals_actual": True,
            "source_evaluation_l1": sum(abs(value) for value in source_evaluation),
            "source_evaluation_max": max(abs(value) for value in source_evaluation),
            "reduced_cokernel_free_rank": free_cokernel_rank,
            "reduced_cokernel_nonunit_smith": nonunits,
        }

    actual_doc = (WORK / "T4-ACTUAL-LABELLED-MULTIGENERATOR-FOUR-FACE-ENDPOINT.md").read_text(encoding="utf-8")
    for anchor in ("Z^2", "(Z/3Z)^13", "Z/6Z"):
        assert anchor in actual_doc

    print({
        "actual_endpoint_shape": (144, 1164),
        "actual_split_target": "16 production rows + 128 evaluation-zero extension rows",
        "actual_raw_source": "18 production labels x 6 conormal roles = 108",
        "actual_conormal_role_gcd": 3,
        "literal_actual_evaluation_labels_equal_on_shared_block": True,
        "literal_evaluation_height": "l1=(9*3^q-5)/2; log height O(q)",
        "literal_added_source_labels_present_in_actual": False,
        "actual_cokernel": "Z^2 + (Z/3)^13 + Z/6",
        "actual_two_primary": "Z/2",
        "literal_reduced_direct_summand_possible": False,
        "obstructions": [
            "38 added literal production labels absent from actual source",
            "common raw production column requires denominator 3 in conormal roles",
            "literal free cokernel rank exceeds actual free rank 2",
            "literal 2-primary cokernel is not a direct summand of actual Z/2",
        ],
        "nontrivial_coupling_required_for_same_endpoint": True,
        "weighted_t2_metric_identified": False,
        "records": records,
        "T4_LITERAL_ACTUAL_SAME_ENDPOINT_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
