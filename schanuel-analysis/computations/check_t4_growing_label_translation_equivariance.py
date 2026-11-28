#!/usr/bin/env python3
"""Exact checks for growing-label translation and its right-halo obstruction."""

from __future__ import annotations

from pathlib import Path
import sys

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from check_t4_coefficient_fibre_afin_literal_chain_lift import actual_afin
from crc_wmtt_four_face_totalization import four_face_completion
from t4_actual_labelled_multigenerator_four_face import (
    evaluated_conormal_cell,
)
from t4_production_conormal_window_embedding import (
    phi_entry,
    production_matrix,
    source_labels,
    spencer_successors,
    target_labels,
)


ROOT = HERE.parent
REPORT = ROOT / "T4-GROWING-LABEL-TRANSLATION-EQUIVARIANCE-NOGO-AUDIT.md"


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[index, index]))
        for index in range(min(normal.shape))
        if normal[index, index]
    )


def coefficient_shift_covariance() -> None:
    """Check the literal formula behind the all-cutoff covariance theorem."""
    for shift in range(5):
        for t in range(5):
            for s in range(4):
                for colour in range(3):
                    for jet in range(3):
                        for mode in range(3):
                            for order in range(4):
                                assert phi_entry(
                                    (t + shift, colour, jet),
                                    (s + shift, mode, order),
                                ) == phi_entry(
                                    (t, colour, jet), (s, mode, order)
                                )


def conormal_and_four_face_covariance() -> None:
    """The remaining literal factors are copies or tensor identities."""
    _, (c1, c2, c3) = evaluated_conormal_cell(3)
    for matrix in (c1, c2, c3):
        assert all(value.q == 1 for value in matrix)

    d1, d2, *_ = four_face_completion()
    assert d1 * d2 == sp.zeros(d1.rows, d2.cols)

    # A translated two-cell production packet has the same endpoint blocks.
    base_sources = source_labels(1, modes=2, orders=3)
    base_targets = target_labels(1, ordinary_order=1, colours=1)
    base = production_matrix(base_targets, base_sources)
    for shift in range(1, 5):
        translated_sources = [
            (s + shift, mode, order) for s, mode, order in base_sources
        ]
        translated_targets = [
            (t + shift, colour, jet) for t, colour, jet in base_targets
        ]
        translated = production_matrix(translated_targets, translated_sources)
        assert translated == base
        assert sp.kronecker_product(translated, c1) == sp.kronecker_product(
            base, c1
        )


def spencer_affine_commutator() -> None:
    """Translation has a one-edge defect, not strict Spencer equivariance."""
    for shift in range(6):
        for s in range(1, 7):
            for mode in range(3):
                for order in range(1, 6):
                    old = spencer_successors((s, mode, order))
                    new = spencer_successors((s + shift, mode, order))
                    assert old == [((s - 1, mode, order - 1), -s * order)]
                    assert new == [
                        ((s + shift - 1, mode, order - 1), -(s + shift) * order)
                    ]
                    assert new[0][1] - old[0][1] == -shift * order


def repeated_ordinary_jet_map(rows, matrix: sp.Matrix, q: int) -> sp.Matrix:
    """Apply matrix to every (colour, jet=0/1) pair, including the halo."""
    row_index = {label: index for index, label in enumerate(rows)}
    result = sp.eye(len(rows))
    for t, colour, jet in rows:
        for source_jet in range(2):
            result[
                row_index[(t, colour, jet)],
                row_index[(t, colour, source_jet)],
            ] = matrix[jet, source_jet]
    return result


def right_halo_counterfamily() -> dict:
    afin = actual_afin()
    beta = int(afin[0, 1])
    assert beta == 69972
    witnesses = {}
    for q in range(1, 9):
        rows = target_labels(q, ordinary_order=1, colours=1)
        columns = source_labels(q, modes=2, orders=3)
        phi = production_matrix(rows, columns)
        row_index = {label: index for index, label in enumerate(rows)}
        column_index = {label: index for index, label in enumerate(columns)}
        top_zero = row_index[(q + 1, 0, 0)]
        top_one = row_index[(q + 1, 0, 1)]
        source = column_index[(q, 1, 0)]

        # jet=0 requires t=s, so this padded top row annihilates Phi.
        assert phi[top_zero, :] == sp.zeros(1, phi.cols)
        # jet=1 has its u=1 Toeplitz term at the same top coefficient degree.
        assert phi[top_one, source] == 1

        repeated = repeated_ordinary_jet_map(rows, afin, q)
        curvature = repeated * phi
        assert curvature[top_zero, source] == beta
        witnesses[q] = int(curvature[top_zero, source])

    return {
        "all_q_formula": (
            "e_(q+1,0,0)^T Phi_q=0; "
            "e_(q+1,0,0)^T J_A Phi_q=A_01 on column (q,1,0)"
        ),
        "actual_A_fin_01": beta,
        "regression_q_1_to_8": witnesses,
    }


def interior_cutoff_is_not_window_natural() -> None:
    """Avoiding the halo repairs rank membership but breaks q-inclusions."""
    afin = actual_afin()
    for q in range(1, 6):
        rows_q = target_labels(q, ordinary_order=1, colours=1)
        rows_next = target_labels(q + 1, ordinary_order=1, colours=1)
        index_q = {label: index for index, label in enumerate(rows_q)}
        index_next = {label: index for index, label in enumerate(rows_next)}

        def interior(rows, cutoff):
            index = {label: i for i, label in enumerate(rows)}
            result = sp.eye(len(rows))
            for t, colour, jet in rows:
                if t <= cutoff:
                    for source_jet in range(2):
                        result[index[(t, colour, jet)], index[(t, colour, source_jet)]] = afin[
                            jet, source_jet
                        ]
            return result

        j_q = interior(rows_q, q)
        j_next = interior(rows_next, q + 1)
        shared = (q + 1, 0, 0)
        shared_one = (q + 1, 0, 1)
        assert j_q[index_q[shared], index_q[shared_one]] == 0
        assert j_next[index_next[shared], index_next[shared_one]] == afin[0, 1]


def smith_replication_ledger() -> dict:
    afin = actual_afin()
    local = smith_factors(afin)
    assert local == (294, 765576)
    data = {}
    for q in range(1, 5):
        copies = 2 * (q + 2)  # two colours, including the right halo.
        repeated = sp.diag(*([afin] * copies))
        factors = smith_factors(repeated)
        assert factors == tuple(sorted(local * copies))
        assert int(repeated.det()) == int(afin.det()) ** copies
        data[q] = {
            "copies": copies,
            "v7_det": copies * 5,
            "maximum_entry": max(abs(int(value)) for value in repeated),
        }
    return {
        "local_smith": local,
        "local_v7_det": 5,
        "window_data": data,
        "once_paid_owner_preserved": False,
    }


def report_tokens() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "MOVING-PACKET PRODUCTION TRANSLATION:                 EXACT",
        "SPENCER TRANSLATION:                                  AFFINE ONE-EDGE DEFECT",
        "ARBITRARY REPEATED TWO-JET A_fin LIFT:                FALSE OVER Q",
        "ADJACENT-WINDOW NATURAL INTERIOR REPAIR:              FALSE",
        "ONCE-PAID SMITH OWNER UNDER LABELWISE REPETITION:      FALSE",
        "SCHANUEL PROVED:                                      FALSE",
    ):
        assert token in text


def main() -> None:
    coefficient_shift_covariance()
    conormal_and_four_face_covariance()
    spencer_affine_commutator()
    counterfamily = right_halo_counterfamily()
    interior_cutoff_is_not_window_natural()
    smith = smith_replication_ledger()
    report_tokens()
    print(
        {
            "coefficient_translation_covariance": True,
            "conormal_copy_translation_covariance": True,
            "four_face_tensor_translation_covariance": True,
            "spencer_commutator": "-shift*euler_order on one returned edge",
            "right_halo_counterfamily": counterfamily,
            "interior_repair_window_natural": False,
            "smith_replication": smith,
            "maximum_entry_growth_under_copy": "none",
            "rational_chain_lift_for_actual_repeated_A_fin": False,
        }
    )
    print("T4_GROWING_LABEL_TRANSLATION_EQUIVARIANCE=PASS")


if __name__ == "__main__":
    main()
