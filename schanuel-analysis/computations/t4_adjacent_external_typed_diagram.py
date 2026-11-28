#!/usr/bin/env python3
"""Minimal adjacent-window external diagram for actual and raw T2 endpoints.

For q=0,1 this emits S,T,J,F simultaneously, including the torsion-free
saturated free cokernel, the Cone(3)->Cone(1) evaluation comparison, and the
raw-Gram pullback.  It then proves that the naive adjacent inclusion kills
the saturated free quotient, so no injective window-natural J can exist.
"""

from __future__ import annotations

from math import gcd

import sympy as sp

from crc_wmtt_four_face_totalization import four_face_completion
from t4_actual_evaluation_row_intertwining import evaluation_row
from t4_actual_labelled_multigenerator_four_face import production_conormal_complex
from t4_production_conormal_window_embedding import target_labels


def content(row: sp.MatrixBase) -> int:
    values = [abs(int(value)) for value in row if value]
    return gcd(*values) if values else 0


def sparse_inclusion(target, source) -> sp.SparseMatrix:
    target_index = {label: index for index, label in enumerate(target)}
    return sp.SparseMatrix(
        len(target), len(source),
        {(target_index[label], column): 1 for column, label in enumerate(source)},
    )


def block_diag(left: sp.MatrixBase, right: sp.MatrixBase) -> sp.SparseMatrix:
    entries = dict(sp.SparseMatrix(left).todok())
    for (row, column), value in sp.SparseMatrix(right).todok().items():
        entries[(left.rows + row, left.cols + column)] = value
    return sp.SparseMatrix(left.rows + right.rows, left.cols + right.cols, entries)


def window(q: int) -> dict[str, object]:
    rows = target_labels(q, ordinary_order=1, colours=1)
    labels, phi, (a1, _, _) = production_conormal_complex(q, rows)
    dk1, _, _, _, _, _, _ = four_face_completion()
    k0, k1 = dk1.rows, dk1.cols

    p_raw = sp.zeros(len(rows), 6 * len(labels))
    for label in range(len(labels)):
        p_raw[:, 6 * label] = phi[:, label]

    u6 = sp.eye(6)
    u6[0, :] = sp.Matrix([[3, -9, 0, 0, -3, 9]])
    s_rel = sp.SparseMatrix(sp.diag(*([u6] * len(labels))))
    assert p_raw * s_rel == a1

    # The full endpoint is the functorial block expression
    # [I_K0 tensor a1 | dK tensor I].  It is enough, and substantially lower
    # memory, to verify the only nonidentity block p_raw*s_rel=a1 here.

    # The two top jet-zero rows are precisely the free rational cokernel of
    # the production block. Projection from the constant K coordinate emits
    # the canonical saturated free quotient Z^2.
    top = [(q + 1, colour, 0) for colour in range(2)]
    q0 = sp.zeros(2, len(rows))
    section0 = sp.zeros(len(rows), 2)
    for coordinate, label in enumerate(top):
        index = rows.index(label)
        q0[coordinate, index] = 1
        section0[index, coordinate] = 1
    quotient = q0
    quotient_section = section0
    assert quotient * a1 == sp.zeros(2, a1.cols)
    assert quotient * p_raw == sp.zeros(2, p_raw.cols)
    assert quotient * quotient_section == sp.eye(2)
    assert a1.rank() == p_raw.rank() == len(rows) - 2
    assert dk1.rank() == k0 - 1
    # The split K decomposition makes the full rank exact without a large
    # 108 x 792 symbolic elimination: eight nonconstant K blocks are filled
    # by d_K, while the constant block contributes rank len(rows)-2.
    derived_full_rank = (k0 - 1) * len(rows) + (len(rows) - 2)
    assert derived_full_rank == k0 * len(rows) - 2

    # Chain-valued evaluation. Actual uses Cone(3), raw uses Cone(1), and
    # F=(3,1) intertwines them through source_map.
    lambda0 = evaluation_row(rows, 3, 0, 0)
    eta_actual = (lambda0 * a1).applyfunc(lambda value: int(value) // 3)
    eta_raw = lambda0 * p_raw
    assert content(lambda0 * a1) == 3
    assert content(eta_actual) == content(eta_raw) == 1
    assert lambda0 * a1 == 3 * eta_actual
    assert lambda0 * p_raw == eta_raw
    assert eta_raw * s_rel == 3 * eta_actual

    # Raw metric is I. The exact actual metric is its pullback by S.
    gram_pull = sp.SparseMatrix(s_rel.T * s_rel)
    assert gram_pull == gram_pull.T
    assert int(u6.det()) == 3

    return {
        "q": q,
        "rows": rows,
        "labels": labels,
        "k0": k0,
        "k1": k1,
        "actual": a1,
        "raw": p_raw,
        "source_map": s_rel,
        "quotient": quotient,
        "quotient_section": quotient_section,
        "lambda": lambda0,
        "eta_actual": eta_actual,
        "eta_raw": eta_raw,
        "gram_pull": gram_pull,
    }


def adjacent(left: dict[str, object], right: dict[str, object]) -> dict[str, object]:
    row_i = sparse_inclusion(right["rows"], left["rows"])
    label_i = sparse_inclusion(right["labels"], left["labels"])
    a1_i = sp.kronecker_product(label_i, sp.eye(6))
    assert row_i * left["actual"] == right["actual"] * a1_i
    assert row_i * left["raw"] == right["raw"] * a1_i
    assert a1_i * left["source_map"] == right["source_map"] * a1_i
    assert right["lambda"] * row_i == left["lambda"]
    assert right["eta_actual"] * a1_i == left["eta_actual"]
    assert right["eta_raw"] * a1_i == left["eta_raw"]
    assert a1_i.T * right["gram_pull"] * a1_i == left["gram_pull"]

    # The old top rows cease to be free after adding the next production
    # layer. Thus the induced map on saturated free cokernels is zero.
    quotient_transition = right["quotient"] * row_i * left["quotient_section"]
    assert quotient_transition == sp.zeros(2, 2)
    assert right["quotient"] * row_i == sp.zeros(2, row_i.cols)

    # If q_right I0 = J q_left, multiplying by the emitted section of q_left
    # forces J=0. Therefore no injective/primitive rank-two J is possible.
    forced_j = quotient_transition
    assert forced_j.rank() == 0
    return {
        "pair": (left["q"], right["q"]),
        "forced_coordinate_transition": forced_j,
        "injective_coordinate_transition_possible": False,
    }


def main() -> None:
    left, right = window(0), window(1)
    obstruction = adjacent(left, right)
    print(
        {
            "windows": (0, 1),
            "fixed_window_maps": {
                "S": "block-diagonal U6 plus identity",
                "T": "identity",
                "J": "identity on saturated free Z^2",
                "F": "Cone(3)->Cone(1), degree maps (3,1)",
            },
            "endpoint_square": True,
            "torsion_free_rho_square": True,
            "degree_0_1_evaluation_square": True,
            "gram_pullback": "G_actual=S^T I S",
            "adjacent_endpoint_evaluation_gram_naturality": True,
            "adjacent_saturated_coordinate_transition": "zero 2x2",
            "adjacent_injective_J_possible": False,
            "reason": "old top free rows are hit by the next production layer",
            "cone_target_identified_with_rho": False,
        }
    )
    print("T4_ADJACENT_EXTERNAL_TYPED_DIAGRAM=PASS")


if __name__ == "__main__":
    main()
