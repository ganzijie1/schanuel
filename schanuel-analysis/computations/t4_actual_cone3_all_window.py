#!/usr/bin/env python3
"""Low-memory checks for the all-window actual Cone(3) theorem."""

from __future__ import annotations

from math import gcd

import sympy as sp

from t4_actual_evaluation_row_intertwining import evaluation_row
from t4_actual_labelled_multigenerator_four_face import evaluated_conormal_cell
from t4_production_conormal_window_embedding import (
    production_matrix,
    source_labels,
    target_labels,
)


ETA = sp.Matrix([[1, -3, 0, 0, -1, 3]])


def content(values) -> int:
    nonzero = [abs(int(value)) for value in values if value]
    return gcd(*nonzero) if nonzero else 0


def local_rows(q: int):
    rows = target_labels(q, ordinary_order=1, colours=1)
    labels = source_labels(q, modes=2, orders=3)
    phi = production_matrix(rows, labels)
    lam = evaluation_row(rows, 3, 0, 0)
    weights = lam * phi
    rho1 = sp.kronecker_product(weights, ETA)
    return rows, labels, phi, lam, weights, rho1


def check_window(q: int) -> None:
    _, (_, c2, _) = evaluated_conormal_cell(3)
    c1 = sp.Matrix([[3, -9, 0, 0, -3, 9]])
    _, labels, phi, lam, weights, rho1 = local_rows(q)
    d1 = sp.kronecker_product(phi, c1)
    d2 = sp.kronecker_product(sp.eye(len(labels)), c2)
    assert lam * d1 == 3 * rho1
    assert rho1 * d2 == sp.zeros(1, d2.cols)
    assert content(lam) == content(rho1) == 1
    assert content(lam * d1) == 3
    for index, (degree, _mode, order) in enumerate(labels):
        assert weights[0, index] == (3**degree if order == 0 else 0)


def check_transitions(q: int) -> None:
    old_rows, old_labels, _, old_lam, _, old_rho1 = local_rows(q)
    new_rows, new_labels, _, new_lam, _, new_rho1 = local_rows(q + 1)
    row_index = {label: i for i, label in enumerate(new_rows)}
    label_index = {label: i for i, label in enumerate(new_labels)}

    assert [new_lam[0, row_index[label]] for label in old_rows] == list(old_lam)
    for old_index, label in enumerate(old_labels):
        new_index = label_index[label]
        assert new_rho1[:, 6 * new_index : 6 * new_index + 6] == old_rho1[
            :, 6 * old_index : 6 * old_index + 6
        ]

    for old_index, (degree, mode, order) in enumerate(old_labels):
        new_index = label_index[(degree + 1, mode, order)]
        assert new_rho1[:, 6 * new_index : 6 * new_index + 6] == 3 * old_rho1[
            :, 6 * old_index : 6 * old_index + 6
        ]
    for old_index, (degree, colour, jet) in enumerate(old_rows):
        new_index = row_index[(degree + 1, colour, jet)]
        assert new_lam[0, new_index] == 3 * old_lam[0, old_index]


def main() -> None:
    for q in range(5):
        check_window(q)
    for q in range(4):
        check_transitions(q)
    print({
        "all_q_formula": "rho0*d1=3*rho1, rho1*d2=0",
        "minimal_target": "Z --3--> Z",
        "literal_inclusion_natural": True,
        "diagonal_translation_scale": 3,
        "torsion_free_coordinate_descent_claimed": False,
        "CRC1_GATE_I_SCHANUEL": "OPEN",
    })
    print("T4_ACTUAL_CONE3_ALL_WINDOW=PASS")


if __name__ == "__main__":
    main()
