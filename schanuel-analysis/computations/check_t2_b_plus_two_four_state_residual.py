"""Exact checker for the T2 four-state companion and residual polynomial."""

from __future__ import annotations

import argparse
from functools import lru_cache
from pathlib import Path

import sympy as sp

from check_t2_b_plus_two_augmented_transfer import augmented_connection
from t2_boundary_signed_cone import boundary_data
from t2_defect_quotient_minor import missing_coordinate_constraints


SECTION = sp.eye(4)[:, :2]


@lru_cache(maxsize=None)
def frame(B: int) -> sp.Matrix:
    return boundary_data(B)["pre_defect"]


@lru_cache(maxsize=None)
def defect_map(B: int) -> sp.Matrix:
    constraints, _ = missing_coordinate_constraints(B)
    return constraints * frame(B)


@lru_cache(maxsize=None)
def coordinate_change(B: int) -> sp.Matrix:
    result = (augmented_connection(B) * frame(B))[:4, :]
    assert result.det() != 0
    assert augmented_connection(B) * frame(B) == frame(B + 2) * result
    return result


@lru_cache(maxsize=None)
def coupled_blocks(B: int):
    current = defect_map(B)
    change = coordinate_change(B)
    next_pulled = defect_map(B + 2) * change
    second_next_pulled = (
        defect_map(B + 4) * coordinate_change(B + 2) * change
    )
    return current, next_pulled, second_next_pulled, change


def record(B: int, include_companion: bool = True) -> dict:
    current, next_pulled, second_next_pulled, change = coupled_blocks(B)
    state = current.col_join(next_pulled)

    companion = None
    if include_companion:
        assert state.det() != 0
        shifted_state = next_pulled.col_join(second_next_pulled)
        companion = shifted_state * state.inv(method="DM")
        assert companion[:2, :] == sp.zeros(2, 2).row_join(sp.eye(2))
        assert companion * state == shifted_state

    current_section = current * SECTION
    target_section = defect_map(B + 2) * SECTION
    target_from_old_coordinates = next_pulled * change.inv(method="DM") * SECTION
    assert target_from_old_coordinates == target_section

    residual = sp.factor(
        current_section.det()
        * (next_pulled * change.adjugate() * SECTION).det()
    )
    expected = sp.factor(
        change.det() ** 2
        * current_section.det()
        * target_section.det()
    )
    assert sp.factor(residual - expected) == 0

    section_transfer = target_section * current_section.inv(method="DM")
    alpha, beta, gamma, delta = tuple(section_transfer)
    cross_gap = sp.factor(beta * (-gamma) - (-alpha) * delta)
    assert sp.factor(
        cross_gap
        - residual / (change.det() ** 2 * current_section.det() ** 2)
    ) == 0

    a, b, c, d = tuple(current_section)
    A, upper_right, C, D = tuple(target_section)
    polynomial_cross = sp.factor(
        (upper_right * a - A * b) * (D * c - C * d)
        - (upper_right * c - A * d) * (D * a - C * b)
    )
    assert sp.factor(
        polynomial_cross - current_section.det() * target_section.det()
    ) == 0

    return {
        "B": B,
        "state_invertible": state.det() != 0,
        "companion_checked": companion is not None,
        "current_minor_negative": current_section.det() < 0,
        "target_minor_negative": target_section.det() < 0,
        "residual_positive": residual > 0,
        "adjugate_identity_checked": True,
        "cross_polynomial_checked": True,
        "lower_block": companion[2:, :] if companion is not None else None,
    }


def rational_degree_two_screen(records: list[dict]) -> dict:
    result = {}
    for parity, start in (("odd", 5), ("even", 6)):
        selected = [item for item in records if item["B"] % 2 == start % 2]
        assert len(selected) == 6
        ranks = []
        for position in range(8):
            rows = []
            for item in selected:
                B = sp.Integer(item["B"])
                value = item["lower_block"][position]
                rows.append(
                    [B**degree for degree in range(3)]
                    + [-value * B**degree for degree in range(3)]
                )
            rank = sp.Matrix(rows).rank()
            assert rank == 6
            ranks.append(rank)
        result[parity] = {
            "samples": tuple(item["B"] for item in selected),
            "eight_entry_fit_matrix_ranks": tuple(ranks),
            "degree_at_most_two_rational_fit": False,
        }
    return result


def check_report() -> None:
    root = Path(__file__).resolve().parents[1]
    text = (root / "T2-B-PLUS-TWO-FOUR-STATE-RESIDUAL.md").read_text(
        encoding="utf-8"
    )
    for anchor in (
        "F_B=[N_B] W_B^(-1)",
        "[0   I_2]",
        "J_B^(-1)E",
        "Pi_B:=det(M_BE) det(N_B adj(J_B)E)",
        "Pi_B=(det J_B)^2 m_B m_(B+2)",
        "beta_B(-gamma_B)>(-alpha_B)delta_B",
        "rank six",
        "FINITE SCAN",
        "all-`B` theorem `m_B<0` remains open",
    ):
        assert anchor in text, f"missing report anchor: {anchor!r}"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--full-screen", action="store_true")
    args = parser.parse_args()
    check_report()

    values = range(5, 17) if args.full_screen else range(5, 9)
    records = [record(B) for B in values]
    assert all(item["state_invertible"] for item in records)
    assert all(item["current_minor_negative"] for item in records)
    assert all(item["target_minor_negative"] for item in records)
    assert all(item["residual_positive"] for item in records)

    screen = rational_degree_two_screen(records) if args.full_screen else None
    print({
        "all_parameter_identities": {
            "four_state_companion": "conditional on det W_B != 0",
            "moving_section": "C_(B+2)=N_B J_B^-1 E",
            "residual": "Pi_B=(det J_B)^2 m_B m_(B+2)",
            "cross_gap":
                "beta*(-gamma)-(-alpha)*delta=Pi_B/((det J_B)^2*m_B^2)",
        },
        "finite_records_only": [
            {key: value for key, value in item.items() if key != "lower_block"}
            for item in records
        ],
        "optional_degree_two_screen": screen,
        "all_B_residual_positivity_proved": False,
        "minimum_remaining_polynomial":
            "Pi_B=det(M_BE)*det(N_B*adj(J_B)*E)",
        "T2_B_PLUS_TWO_FOUR_STATE_RESIDUAL": "PASS",
    })


if __name__ == "__main__":
    main()
