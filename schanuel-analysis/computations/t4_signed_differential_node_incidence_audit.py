#!/usr/bin/env python3
"""Regression checks for the signed-differential node-incidence ledger."""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp

from crc_wmtt_four_face_totalization import four_face_completion
from t4_arbitrary_resolution_hasse_prolongation import prolong
from t4_production_conormal_window_embedding import phi_entry, spencer_successors


ROOT = Path(__file__).resolve().parents[1]
JSON_PATH = Path(__file__).with_suffix(".json")
DOC_PATH = ROOT / "T4-SIGNED-DIFFERENTIAL-NODE-INCIDENCE-AUDIT.md"


def require_text(path: Path, anchors: tuple[str, ...]) -> None:
    text = path.read_text(encoding="utf-8")
    for anchor in anchors:
        assert anchor in text, (path.name, anchor)


def main() -> None:
    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    blocks = {block["id"]: block for block in data["blocks"]}
    assert set(blocks) == {
        "production_map",
        "spencer_arrow",
        "relation_resolution",
        "hasse_prolongation",
        "four_face_split",
        "evaluation_augmentation",
    }
    assert data["global_all_window_matrix_emitted"] is False
    assert data["actual_full_differential_roy_node_preserving_verified"] is False
    assert data["literal_node_grading_required_for_raw_roy_smallness"] is False
    assert data["raw_folded_evaluation_B_raw_is_subcritical"] is True
    assert data["remaining_roy_halo_term"].startswith("H_change(N)")
    assert data["finite_actual_endpoint_emitted"] is True
    assert data["finite_prototype_extrapolated"] is False
    assert len(data["literal_nodewise_globalization_interface"]) == 5
    assert "ACTUAL_FULL_DIFFERENTIAL_ROY_NODE_PRESERVING" in data["open_statuses"]

    required_fields = (
        "input_label",
        "output_label",
        "node_effect",
        "order_shift",
        "height",
        "scope",
        "status",
        "evidence",
    )
    for block in blocks.values():
        assert all(block[field] for field in required_fields)

    # A production mode and a target colour are not identically typed. The
    # exact finite column used in the documentation detects this distinction.
    column = (1, 1, 2)
    assert phi_entry((1, 0, 0), column) == 0
    assert phi_entry((1, 1, 0), column) == 2
    assert phi_entry((1, 1, 1), column) == 4
    assert phi_entry((2, 1, 1), column) == 2
    multi_colour_column = (1, 1, 0)
    assert phi_entry((1, 0, 0), multi_colour_column) == 1
    assert phi_entry((1, 1, 0), multi_colour_column) == 2

    # The one displayed Spencer component preserves m and lowers s,k once.
    successor, coefficient = spencer_successors((5, 7, 3))[0]
    assert successor == (4, 7, 2)
    assert coefficient == -15

    # Hasse incidence is lower triangular inside a fixed direction copy.
    x = sp.symbols("x")
    hasse = prolong(sp.Matrix([[x]]), 2)
    assert hasse.shape == (3, 3)
    assert hasse[0, 1] == hasse[0, 2] == hasse[1, 2] == 0
    assert hasse[2, 1] == 2

    # The checked four-face object is finite and has only unit K-coefficients.
    d1, d2, _, _, _, lower, upper = four_face_completion()
    assert (d2.cols, d1.cols, d1.rows) == (4, 12, 9)
    assert len(lower) == len(upper) == 4
    assert {abs(int(value)) for value in d1 if value} == {1}
    assert {abs(int(value)) for value in d2 if value} == {1}

    require_text(
        ROOT / "computations/t4_actual_labelled_multigenerator_four_face.py",
        (
            "This is only a finite two-generator instance.",
            "dK+(-1)^i dA",
            "production_conormal_complex",
        ),
    )
    require_text(
        ROOT / "T4-FFR-HASSE-ADJACENCY-AUDIT.md",
        (
            "do not display the complete signed integer differential",
            "Four-face support is insufficient",
        ),
    )
    require_text(
        ROOT / "T4-ARBITRARY-RESOLUTION-HASSE-PROLONGATION-THEOREM.md",
        (
            "J_k(A) J_k(B)=J_k(AB)",
            "joint all-parameter collar theorem",
        ),
    )
    require_text(
        ROOT / "computations/t4_actual_evaluation_row_intertwining.py",
        (
            '"arbitrary_relation_evaluation_claimed": False',
            '"all_window_coupling_evaluation_claimed": False',
        ),
    )
    require_text(
        DOC_PATH,
        (
            "production target label `j` are different axes",
            "finite split prototype closed; actual all-window four-face node",
            "Global basis schema",
            "raw folded evaluation ledger B_raw=o(N^u)                    CLOSED",
            "augmented endpoint change H_change=o(N^u)                    OPEN",
            "actual full differential Roy-node preserving                 OPEN",
        ),
    )

    print(
        {
            "blocks_audited": len(blocks),
            "production_mode_colour_types_distinguished": True,
            "spencer_mode_preserved": True,
            "hasse_within_copy_only": True,
            "finite_four_face_not_extrapolated": True,
            "global_all_window_matrix_emitted": False,
            "actual_full_node_preservation_verified": False,
            "literal_nodewise_interface_fields": len(
                data["literal_nodewise_globalization_interface"]
            ),
        }
    )
    print("T4_SIGNED_DIFFERENTIAL_NODE_INCIDENCE_AUDIT=PASS")


if __name__ == "__main__":
    main()
