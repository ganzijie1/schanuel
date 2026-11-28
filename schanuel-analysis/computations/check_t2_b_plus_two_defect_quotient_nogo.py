"""Exact audit of the attempted two-dimensional B -> B+2 defect transfer.

The B=5 rank computation is a genuine counterexample to all-B quotient
descent.  The wider loop is explicitly a finite regression only.
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

import sympy as sp

from check_t2_b_plus_two_augmented_transfer import augmented_connection
from t2_boundary_signed_cone import boundary_data
from t2_defect_quotient_minor import missing_coordinate_constraints


PRIME = 1_000_003


@lru_cache(maxsize=None)
def canonical_predefect(B: int) -> sp.Matrix:
    return boundary_data(B)["pre_defect"]


def mod_rational(value: sp.Rational) -> int:
    value = sp.Rational(value)
    denominator = int(value.q) % PRIME
    assert denominator != 0
    return (int(value.p) % PRIME) * pow(denominator, -1, PRIME) % PRIME


def sign(value: sp.Rational) -> int:
    return 1 if value > 0 else -1 if value < 0 else 0


def record(B: int) -> dict:
    source = canonical_predefect(B)
    target = canonical_predefect(B + 2)
    connection = augmented_connection(B)
    constraints, _ = missing_coordinate_constraints(B)
    next_constraints, _ = missing_coordinate_constraints(B + 2)

    # The ambient connection carries planes, with a nontrivial canonical
    # four-coordinate change between their graph frames.
    coordinate_change = (connection * source)[:4, :]
    assert coordinate_change.det() != 0
    assert connection * source == target * coordinate_change

    current = constraints * source
    transported_next = next_constraints * connection * source
    canonical_next = next_constraints * target
    assert transported_next == canonical_next * coordinate_change
    assert current.rank() == transported_next.rank() == 2

    stacked = current.col_join(transported_next)
    stack_determinant = sp.factor(stacked.det())

    left = current[:, :2]
    right = current[:, 2:]
    if left.det() != 0:
        kernel_frame = (-left.inv(method="DM") * right).col_join(sp.eye(2))
        assert current * kernel_frame == sp.zeros(2, 2)
        next_on_old_kernel = transported_next * kernel_frame
    else:
        kernel_frame = None
        next_on_old_kernel = None

    current_section = current[:, :2]
    next_section = canonical_next[:, :2]
    assert current_section.det() != 0
    section_transfer = next_section * current_section.inv(method="DM")
    assert section_transfer * current_section == next_section
    assert sp.factor(
        section_transfer.det()
        - next_section.det() / current_section.det()
    ) == 0

    alpha, beta, gamma, delta = tuple(section_transfer)
    cross_gap = sp.factor(beta * (-gamma) - (-alpha) * delta)
    assert sp.factor(cross_gap - section_transfer.det()) == 0

    return {
        "B": B,
        "stack_rank": stacked.rank(),
        "stack_determinant": stack_determinant,
        "stack_determinant_mod_p": mod_rational(stack_determinant),
        "old_kernel_maps_isomorphically": (
            next_on_old_kernel is not None
            and next_on_old_kernel.det() != 0
        ),
        "old_kernel_image_det_mod_p": (
            mod_rational(next_on_old_kernel.det())
            if next_on_old_kernel is not None else None
        ),
        "current_minor_sign": sign(current_section.det()),
        "next_minor_sign": sign(next_section.det()),
        "section_transfer_signs": tuple(sign(entry) for entry in section_transfer),
        "section_transfer_det_sign": sign(section_transfer.det()),
        "cross_gap_positive": cross_gap > 0,
    }


def check_report() -> None:
    root = Path(__file__).resolve().parents[1]
    text = (root / "T2-B-PLUS-TWO-DEFECT-QUOTIENT-NOGO.md").read_text(
        encoding="utf-8"
    )
    for anchor in (
        "q_B=C_B^(-1)M_B=[I_2 | R_B]",
        "rank([M_5;N_5])=4",
        "846170 != 0",
        "78393 != 0",
        "there is no Möbius repair",
        "det T_B=m_(B+2)/m_B",
        "y_B z_B > x_B w_B",
        "FINITE SCAN ONLY",
        "all-`B` fixed-minor sign remains open",
    ):
        assert anchor in text, f"missing report anchor: {anchor!r}"

    for forbidden in (
        "m_B<0 for every integer B>=5 is proved",
        "the all-B fixed-minor theorem is closed",
        "finite scan proves",
    ):
        assert forbidden not in text


def main() -> None:
    check_report()
    records = [record(B) for B in range(5, 9)]

    # One exact counterexample is the theorem-level no-go certificate.
    witness = records[0]
    assert witness["B"] == 5
    assert witness["stack_rank"] == 4
    assert witness["stack_determinant_mod_p"] == 846_170
    assert witness["old_kernel_maps_isomorphically"]
    assert witness["old_kernel_image_det_mod_p"] == 78_393

    # These are bounded discoveries, deliberately not all-B assertions.
    assert all(item["stack_rank"] == 4 for item in records)
    assert all(item["current_minor_sign"] == -1 for item in records)
    assert all(item["next_minor_sign"] == -1 for item in records)
    assert all(
        item["section_transfer_signs"] == (-1, 1, -1, 1)
        for item in records
    )
    assert all(item["section_transfer_det_sign"] == 1 for item in records)
    assert all(item["cross_gap_positive"] for item in records)

    print({
        "all_parameter_linear_algebra": {
            "defect_quotient": "q_B=C_B^-1 M_B=[I_2|R_B]",
            "descent_criterion": "rank([M_B;M_(B+2)J_B])=2",
            "section_identity": "det T_B=m_(B+2)/m_B",
        },
        "exact_global_nogo_witness": witness,
        "bounded_scan_only": records,
        "induced_2x2_or_mobius_transfer_exists": False,
        "all_B_fixed_minor_sign_proved": False,
        "minimal_remaining_inequality":
            "beta_B*(-gamma_B) > (-alpha_B)*delta_B",
        "T2_B_PLUS_TWO_DEFECT_QUOTIENT_NOGO": "PASS",
    })


if __name__ == "__main__":
    main()
