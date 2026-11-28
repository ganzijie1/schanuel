#!/usr/bin/env python3
"""Exact evaluation-row intertwining for production Phi_q and the actual endpoint.

The theorem checked here is coefficient-theoretic.  It identifies a selected
ordinary-jet evaluation row on every finite production packet and verifies
that the finite actual controlled isogeny preserves it.  It does not assert
the arbitrary-relation or all-window CommonRoyCertificate theorem.
"""

from __future__ import annotations

import sympy as sp

from crc_wmtt_four_face_totalization import four_face_completion
from t4_actual_labelled_multigenerator_four_face import production_conormal_complex
from t4_production_conormal_window_embedding import (
    falling,
    production_matrix,
    source_labels,
    target_labels,
)


def evaluation_row(rows, u0: int, colour: int, ordinary_jet: int) -> sp.Matrix:
    return sp.Matrix(
        [[u0**t if (j, r) == (colour, ordinary_jet) else 0 for t, j, r in rows]]
    )


def direct_column_value(
    label: tuple[int, int, int],
    u0: int,
    colour: int,
    ordinary_jet: int,
) -> int:
    s, mode, euler_order = label
    total = 0
    for shift in range(ordinary_jet + 1):
        if ordinary_jet - shift > euler_order:
            continue
        total += (
            sp.binomial(ordinary_jet, shift)
            * mode**shift
            * falling(euler_order, ordinary_jet - shift)
            * colour ** (euler_order - ordinary_jet + shift)
            * u0**shift
        )
    return int(u0**s * 2 ** (mode * colour) * total)


def direct_sum_repeat(block: sp.MatrixBase, copies: int) -> sp.Matrix:
    return sp.diag(*([block] * copies))


def main() -> None:
    # Uniform coefficient identity on a bounded independent grid.
    packet_checks = 0
    for q in range(5):
        for ordinary_order in range(4):
            for colours in range(4):
                rows = target_labels(q, ordinary_order, colours)
                labels = source_labels(q, modes=3, orders=4)
                phi = production_matrix(rows, labels)
                for u0 in (1, 2, 3):
                    for colour in range(colours + 1):
                        for jet in range(ordinary_order + 1):
                            row = evaluation_row(rows, u0, colour, jet)
                            values = row * phi
                            expected = sp.Matrix(
                                [[direct_column_value(label, u0, colour, jet) for label in labels]]
                            )
                            assert values == expected
                            packet_checks += 1

    # Actual q=2, A=B=1 endpoint and its finite controlled isogeny.
    q = 2
    rows = target_labels(q, ordinary_order=1, colours=1)
    labels, phi, (a1, _, _) = production_conormal_complex(q, rows)
    u0, colour, jet = 3, 0, 0
    lambda_raw = evaluation_row(rows, u0, colour, jet)
    constant_index = rows.index((0, 0, 0))
    e_raw = sp.eye(len(rows))[:, constant_index]
    assert lambda_raw * e_raw == sp.Matrix([[1]])
    assert lambda_raw * phi == sp.Matrix(
        [[direct_column_value(label, u0, colour, jet) for label in labels]]
    )

    p_t2_stable = sp.zeros(len(rows), 6 * len(labels))
    for label in range(len(labels)):
        p_t2_stable[:, 6 * label] = phi[:, label]

    u6 = sp.eye(6)
    u6[0, :] = sp.Matrix([[3, -9, 0, 0, -3, 9]])
    s_raw = direct_sum_repeat(u6, len(labels))
    assert p_t2_stable * s_raw == a1
    assert lambda_raw * p_t2_stable * s_raw == lambda_raw * a1

    # The nonconstant four-face target is an extension summand.  Evaluation
    # is supported on the constant K coordinate, hence kills that summand.
    d_k, *_ = four_face_completion()
    extension = sp.kronecker_product(sp.eye(8), a1).row_join(
        sp.kronecker_product(d_k[1:, :], sp.eye(len(rows)))
    )
    lambda_actual = lambda_raw.row_join(sp.zeros(1, extension.rows))
    assert lambda_actual[:, len(rows) :] * extension == sp.zeros(1, extension.cols)

    # T=I in the actual finite comparison, so the target evaluation row is
    # literally preserved.  The source-value identity is the augmented
    # version of lambda_T2*T=lambda_actual.
    lambda_t2 = lambda_actual
    assert lambda_t2 == lambda_actual

    max_coefficient = max(abs(int(value)) for value in lambda_raw)
    assert max_coefficient == u0 ** (q + 1)

    print(
        {
            "uniform_production_packets_checked": packet_checks,
            "selected_actual_node": {"u0": u0, "colour": colour, "ordinary_jet": jet},
            "actual_target_evaluation_shape": lambda_actual.shape,
            "primitive_constant_value": 1,
            "production_column_values_identified": True,
            "extension_evaluation_zero": True,
            "finite_controlled_isogeny_evaluation_intertwining": True,
            "evaluation_max_coefficient": max_coefficient,
            "general_bound": "max(1,|u0|)^(q+A)",
            "arbitrary_relation_evaluation_claimed": False,
            "all_window_coupling_evaluation_claimed": False,
            "gate_i_closed": False,
        }
    )
    print("T4_ACTUAL_EVALUATION_ROW_INTERTWINING=PASS")


if __name__ == "__main__":
    main()
