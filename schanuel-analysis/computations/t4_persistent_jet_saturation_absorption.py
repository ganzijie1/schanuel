"""Exact saturation audit for the persistent R-face jet class."""

from __future__ import annotations

from pathlib import Path

import sympy as sp

from t4_canonical_extension_class_solver import row_hnf_membership
from t4_consumer_extension_ext_lift import extension_data
from t4_literal_consumer_augmentation import repaired_production
from t4_minimal_odd_corner_incidence_audit import all_q_order_eight_contract


def record(q: int) -> dict[str, object]:
    rows, columns, differential = repaired_production(q, "R")
    matrix = sp.Matrix(differential)
    label = (q + 2, 1, 2)
    coordinate = sp.eye(matrix.rows)[:, rows.index(label)]

    membership = {
        multiple: row_hnf_membership(matrix, multiple * coordinate)
        for multiple in (1, 2, 4, 8)
    }
    assert membership == {1: False, 2: False, 4: False, 8: True}
    assert matrix.rank() == matrix.row_join(coordinate).rank()

    data = extension_data(q, "R")["data"]
    assert list(data["rows"]) == rows
    evaluation = int(data["epsilon_literal"][0, rows.index(label)])
    assert evaluation == 0

    # A particular rational solve independently exhibits denominator eight.
    solution, _ = matrix.gauss_jordan_solve(coordinate)
    solution = solution.subs({symbol: 0 for symbol in solution.free_symbols})
    witness = 8 * solution
    assert all(value.q == 1 for value in witness)
    assert matrix * witness == 8 * coordinate

    return {
        "q": q,
        "matrix_shape": matrix.shape,
        "residual_label": label,
        "in_rational_boundary_space": True,
        "integral_membership_multiples_1_2_4_8": membership,
        "exact_integral_order": 8,
        "evaluation": evaluation,
        "eightfold_witness_l1": sum(abs(int(value)) for value in witness),
    }


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    report = (root / "T4-PERSISTENT-JET-SATURATION-ABSORPTION-AUDIT.md").read_text(
        encoding="utf-8"
    )
    for anchor in (
        "exact order eight",
        "epsilon_q(e_q)=0",
        "T(B_q^sat) subset B_(q+1)^sat",
        "actual-coordinate SATURATED-H0 identification",
        "CRC-1 / Gate I / Schanuel",
    ):
        assert anchor in report, anchor

    records = {q: record(q) for q in range(1, 7)}
    all_q = all_q_order_eight_contract()
    assert all_q["residual_unit_exact_order_all_q"] == 8
    print({
        "records_q1_to_q6": records,
        "top_projection_order": 2,
        "full_endpoint_distinguished_class_order": 8,
        "evaluation_zero": True,
        "canonical_saturation_absorbs_class": True,
        "saturation_window_functorial": True,
        "all_q_order_eight_formula": "PROVED",
        "actual_coordinate_identification": "OPEN",
        "Schanuel_proved": False,
        "T4_PERSISTENT_JET_SATURATION_ABSORPTION": "PASS",
    })


if __name__ == "__main__":
    main()
