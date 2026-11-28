"""Low-memory exact audit of the first cross-cutoff T2 defect obstruction."""

from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "computations"))

from check_t2_b_plus_two_augmented_transfer import augmented_connection
from t2_boundary_signed_cone import boundary_data
from t2_defect_quotient_minor import missing_coordinate_constraints


REPORT = ROOT / "T4-SAME-OBJECT-CROSS-CUTOFF-RANK2-OBSTRUCTION-AUDIT.md"


def defect_data(cutoff: int):
    source_frame = boundary_data(cutoff)["pre_defect"]
    target_frame = boundary_data(cutoff + 2)["pre_defect"]
    ambient = augmented_connection(cutoff)
    coordinate = (ambient * source_frame)[:4, :]
    assert ambient * source_frame == target_frame * coordinate

    source_rows, _ = missing_coordinate_constraints(cutoff)
    target_rows, _ = missing_coordinate_constraints(cutoff + 2)
    source_defect = source_rows * source_frame
    target_defect = target_rows * target_frame
    pulled_target = target_defect * coordinate
    return (
        source_frame,
        target_frame,
        ambient,
        coordinate,
        source_defect,
        target_defect,
        pulled_target,
    )


def exact_first_step() -> dict[str, object]:
    (
        source_frame,
        target_frame,
        ambient,
        coordinate,
        source_defect,
        target_defect,
        pulled_target,
    ) = defect_data(5)

    stacked = source_defect.col_join(pulled_target)
    source_kernel = sp.Matrix.hstack(*source_defect.nullspace())
    target_kernel = sp.Matrix.hstack(*target_defect.nullspace())
    violation = pulled_target * source_kernel

    assert source_defect.rank() == pulled_target.rank() == 2
    assert stacked.rank() == 4
    assert violation.rank() == 2

    # Keep the compact good-prime witnesses aligned with the earlier audit.
    prime = 1_000_003

    def mod_rational(value: sp.Rational) -> int:
        value = sp.Rational(value)
        return int(value.p) % prime * pow(int(value.q) % prime, -1, prime) % prime

    assert mod_rational(stacked.det()) == 846_170
    assert mod_rational(violation.det()) == 78_393

    section = sp.eye(4)[:, :2]
    source_basis = source_kernel.row_join(section)
    target_basis = target_kernel.row_join(coordinate * section)
    assert source_basis.det() != 0 and target_basis.det() != 0

    corrected = target_basis * source_basis.inv(method="DM")
    correction = corrected - coordinate
    assert corrected * source_kernel == target_kernel
    assert target_defect * corrected * source_kernel == sp.zeros(2, 2)
    assert correction.rank() == 2
    assert corrected.det() != 0

    # Kernel preservation is equivalent to factorization through M_5.
    source_section = source_defect * section
    assert source_section.det() != 0
    output_map = (
        target_defect * corrected * section
        * source_section.inv(method="DM")
    )
    assert target_defect * corrected == output_map * source_defect

    # Lift the minimal correction to the actual ambient pre-defect frame.
    projection = sp.zeros(4, 10)
    projection[:, :4] = sp.eye(4)
    corrected_ambient = (
        ambient + target_frame * correction * projection
    )
    assert corrected_ambient * source_frame == target_frame * corrected
    assert (corrected_ambient - ambient).rank() == 2

    # No lower-rank correction can kill a rank-two restriction on ker M.
    assert (target_defect * correction * source_kernel).rank() == 2
    assert (
        target_defect * correction * source_kernel
        == -violation
    )

    return {
        "cutoff_step": "5->7",
        "stack_rank": stacked.rank(),
        "obstruction_rank_on_old_kernel": violation.rank(),
        "stack_determinant_mod_1000003": mod_rational(stacked.det()),
        "kernel_violation_determinant_mod_1000003": mod_rational(
            violation.det()
        ),
        "minimal_coordinate_correction_rank": correction.rank(),
        "ambient_correction_rank": (corrected_ambient - ambient).rank(),
        "corrected_defect_complex_factorization": True,
    }


def dimension_and_scope_audit() -> dict[str, object]:
    horizontal_rank = 4
    horizontal_pluecker_rank = horizontal_rank * (horizontal_rank - 1) // 2
    moving_rank = 28
    minimum_jet_length = (moving_rank + horizontal_pluecker_rank - 1) // horizontal_pluecker_rank
    assert horizontal_pluecker_rank == 6
    assert minimum_jet_length == 5
    assert horizontal_pluecker_rank * (minimum_jet_length - 1) < moving_rank
    assert horizontal_pluecker_rank * minimum_jet_length >= moving_rank

    report = REPORT.read_text(encoding="utf-8")
    for token in (
        "canonical B->B+2 regular transport through the defect       STRICT NO-GO",
        "minimal central correction rank                             EXACTLY 2",
        "rank-two corrected defect-complex comparison at B=5->7     CONSTRUCTED",
        "contractible stabilization preserving canonical projection IMPOSSIBLE",
        "actual fixed-cutoff residual map J_s                        NOT CONSTRUCTED",
        "RankTwoDefectCorrectionRealization",
        "actual same-object J_s                                OPEN",
        "Gate I / Schanuel                                     OPEN",
    ):
        assert token in report, token

    sources = {
        "T2-B-PLUS-TWO-AUGMENTED-TRANSFER.md": (
            "mathcal A_B P_B = P_{B+2}",
            "zero-curvature square",
        ),
        "T2-B-PLUS-TWO-DEFECT-QUOTIENT-NOGO.md": (
            "rank([M_5;N_5])=4",
            "78393 != 0",
        ),
        "T2-ACTUAL-SOURCE-TO-STATE-TYPING-AUDIT.md": (
            "linear residuals live in the equation-row space",
            "wedge^4 Q^10 -> wedge^2 Q^10",
        ),
        "T2-CENTRAL-FIVE-PACKET-OBSERVABILITY-STATE.md": (
            "five packets are minimal",
            "ALL-B CENTRAL NONVANISHING: OPEN",
        ),
    }
    for filename, anchors in sources.items():
        text = (ROOT / filename).read_text(encoding="utf-8")
        for anchor in anchors:
            assert anchor in text, (filename, anchor)

    return {
        "horizontal_state_rank": horizontal_rank,
        "horizontal_pluecker_capacity": horizontal_pluecker_rank,
        "moving_cutoff_rank": moving_rank,
        "minimum_free_exterior_jet_length": minimum_jet_length,
        "lattice_change_can_repair_rational_kernel_failure": False,
        "contractible_stabilization_preserving_canonical_projection": False,
    }


def main() -> None:
    first_step = exact_first_step()
    scope = dimension_and_scope_audit()
    print({
        "first_step": first_step,
        "scope": scope,
        "all_parameter_cross_cutoff_provider_claimed": False,
        "actual_same_object_J_s_constructed": False,
        "T4_SAME_OBJECT_CROSS_CUTOFF_RANK2_OBSTRUCTION": "PASS",
    })


if __name__ == "__main__":
    main()
