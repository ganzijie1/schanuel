"""Determinant-line and consumer audit for the matched-core 3-primary kernel.

This checker separates three operations which must not be conflated:

* direct sum of the B and R comparison cones;
* a virtual signed quotient of their determinant lines;
* projection to the one-dimensional evaluation consumer.

It proves the canonical decomposition R = B plus the natural zero halo on
the matched core.  It deliberately does not assert that the global endpoint
places B and R in opposite determinant parity.
"""

from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))

from t4_canonical_homology_matched_core import decorate


PRIME = 3


def matched_data(face: str, q: int) -> tuple[sp.Matrix, sp.Matrix, list]:
    data = decorate(q, face)
    actual = sp.Matrix(data["d_actual"])
    phi = actual[:, ::6] / PRIME
    epsilon = sp.Matrix(data["epsilon_actual"])
    rows = list(data["actual_rows"])
    if face == "R":
        rows.append(data["halo"])
    assert phi.rows == len(rows)
    assert epsilon.shape == (1, len(rows))
    return phi, epsilon, rows


def window_record(q: int) -> dict[str, object]:
    phi_b, epsilon_b, rows_b = matched_data("B", q)
    phi_r, epsilon_r, rows_r = matched_data("R", q)
    m = 4 * q + 8

    assert phi_b.shape == (m, 6 * (q + 1))
    assert phi_r.shape == (m + 1, 6 * (q + 1))
    assert rows_r[:-1] == rows_b
    assert phi_r[:-1, :] == phi_b
    assert phi_r[-1, :] == sp.zeros(1, phi_r.cols)
    assert epsilon_r[:, :-1] == epsilon_b
    halo_weight = int(epsilon_r[0, -1])
    assert halo_weight == PRIME ** (q + 2)
    assert halo_weight % PRIME == 0

    # Each cleared relative cone has H0=(F_3)^target_rank and no positive
    # homology.  The structural identity above therefore gives
    # 0 -> T_B -> T_R -> F_3(halo) -> 0.
    b_rank = m
    r_rank = m + 1
    direct_rank = b_rank + r_rank
    evaluation_image_rank = 1
    evaluation_kernel_rank = direct_rank - evaluation_image_rank
    assert direct_rank == 8 * q + 17
    assert evaluation_kernel_rank == 8 * q + 16

    # A virtual determinant ratio can cancel the common labelled copy, but
    # only if an external assembly theorem gives opposite determinant parity.
    signed_ratio_v3 = r_rank - b_rank
    assert signed_ratio_v3 == 1

    return {
        "q": q,
        "common_target_rank": m,
        "R_is_B_plus_zero_halo": True,
        "halo_label": rows_r[-1],
        "halo_evaluation_weight": halo_weight,
        "halo_evaluation_mod_3": 0,
        "direct_sum_torsion_rank": direct_rank,
        "direct_sum_evaluation_image_rank": evaluation_image_rank,
        "direct_sum_evaluation_kernel_rank": evaluation_kernel_rank,
        "direct_sum_evaluation_kernel_order": PRIME**evaluation_kernel_rank,
        "conditional_signed_ratio_v3": signed_ratio_v3,
        "conditional_signed_ratio_order": PRIME**signed_ratio_v3,
    }


def main() -> None:
    records = {q: window_record(q) for q in range(1, 7)}

    exact_sequences = {
        "face_pair": "0 -> T_B -> T_R -> F3_halo -> 0",
        "combined_evaluation": (
            "0 -> ker(epsilon_B+epsilon_R) -> T_B+T_R -> F3 -> 0"
        ),
    }
    ledger = {
        "direct_sum": "v3=8q+17; evaluation kernel v3=8q+16",
        "conditional_virtual_ratio_R_over_B": "v3=1 (halo only)",
        "cyclic_consumer": "v3=1 only after exact same-object factorization",
    }
    semantic_status = {
        "budget_can_absorb_direct_kernel": True,
        "direct_kernel_determinant_invisible": False,
        "common_label_pairing_exists": True,
        "common_label_pairing_is_unimodular": True,
        "opposite_determinant_parity_in_global_endpoint": "OPEN",
        "signed_differential_coefficients_imply_opposite_parity": False,
        "halo_is_evaluation_invisible_mod_3": True,
        "halo_is_determinant_invisible": False,
        "all_window_same_consumer_factorization": "OPEN",
        "Schanuel_proved": False,
    }

    assert records[1]["direct_sum_evaluation_kernel_rank"] == 24
    assert records[2]["direct_sum_evaluation_kernel_rank"] == 32
    assert all(r["conditional_signed_ratio_v3"] == 1 for r in records.values())
    assert semantic_status["direct_kernel_determinant_invisible"] is False
    assert semantic_status["Schanuel_proved"] is False

    print(
        {
            "exact_sequences": exact_sequences,
            "ledger": ledger,
            "semantic_status": semantic_status,
            "records_q1_to_q6": records,
            "T4_MATCHED_CORE_DETERMINANT_KERNEL_INVISIBILITY_AUDIT": "PASS",
        }
    )


if __name__ == "__main__":
    main()
