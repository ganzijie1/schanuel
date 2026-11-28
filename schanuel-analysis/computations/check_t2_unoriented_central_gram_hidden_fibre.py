"""Exact hidden-fibre obstruction for a Gram-only central recurrence.

The construction uses the true B=5 -> B=7 ambient plane connection.  It
keeps the complete current 2 x 4 packet K_5 U fixed while changing hidden
coordinates of U.  The next packet can then be prescribed arbitrarily.
This is an obstruction to a universal recurrence on the current packet; it
is not a counterexample to the distinguished top-cap orbit.
"""

from __future__ import annotations

from itertools import combinations
from pathlib import Path

import sympy as sp

from check_t2_b_plus_two_augmented_transfer import (
    augmented_connection,
    predefect_frame,
)
from t2_defect_quotient_minor import missing_coordinate_constraints


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-UNORIENTED-CENTRAL-GRAM-HIDDEN-FIBRE-AUDIT.md"
PAIRS = tuple(combinations(range(4), 2))


def supported_right_inverse(matrix: sp.Matrix) -> sp.Matrix:
    """Return H with matrix*H=I, using one exact pivot chart."""
    pivots = list(matrix.T.rref()[1])
    assert len(pivots) == matrix.rows
    inverse = matrix[:, pivots].inv(method="DM")
    result = sp.zeros(matrix.cols, matrix.rows)
    for local, ambient in enumerate(pivots):
        result[ambient, :] = inverse[local, :]
    assert matrix * result == sp.eye(matrix.rows)
    return result


def packet(frame: sp.Matrix, covectors: sp.Matrix) -> dict[str, object]:
    pulled = covectors * frame
    minors = tuple(
        sp.cancel(pulled[:, pair].det()) for pair in PAIRS
    )
    gram = sp.cancel((pulled * pulled.T).det())
    assert sp.cancel(gram - sum(value**2 for value in minors)) == 0
    return {
        "matrix": pulled,
        "minors": minors,
        "gram": gram,
        "rank": pulled.rank(),
    }


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "CURRENT PACKET NOT CLOSED; ACTUAL CENTRAL NONVANISHING: OPEN",
        "K_5 V=K_5 U_5",
        "LV=R",
        "surjective onto `Mat_(2x4)(Q)`",
        "does not refute the distinguished",
    ):
        assert anchor in text

    B = 5
    source = predefect_frame(B)
    target = predefect_frame(B + 2)
    connection = augmented_connection(B)
    assert connection * source == target

    current_covectors, _ = missing_coordinate_constraints(B)
    next_covectors, _ = missing_coordinate_constraints(B + 2)
    pulled_next_covectors = next_covectors * connection

    stacked = current_covectors.col_join(pulled_next_covectors)
    assert current_covectors.rank() == 2
    assert pulled_next_covectors.rank() == 2
    assert stacked.rank() == 4
    right_inverse = supported_right_inverse(stacked)

    current = packet(source, current_covectors)
    actual_next = packet(source, pulled_next_covectors)
    assert current["rank"] == actual_next["rank"] == 2
    assert current["gram"] > 0 and actual_next["gram"] > 0

    # For every desired next packet R, E=H[0;R-LU] has K_5 E=0 and
    # (K_7 C_5)E=R-(K_7 C_5)U.  A rank-one R gives the explicit obstruction.
    desired = sp.ones(2, 4)
    perturbation = right_inverse[:, 2:4] * (
        desired - pulled_next_covectors * source
    )
    rival = source + perturbation
    rival_current = packet(rival, current_covectors)
    rival_next = packet(rival, pulled_next_covectors)

    assert rival_current["matrix"] == current["matrix"]
    assert rival_current["minors"] == current["minors"]
    assert rival_current["gram"] == current["gram"]
    assert rival_next["matrix"] == desired
    assert rival_next["rank"] == 1
    assert rival_next["gram"] == 0

    # Both the source and its transported image remain in the same ordinary
    # graph chart.  Thus the obstruction is not caused by a frame collapse.
    assert rival.rank() == 4 and (connection * rival).rank() == 4
    assert rival[:4, :].det() != 0
    assert (connection * rival)[:4, :].det() != 0

    # The linear hidden-fibre map is four independent copies of the
    # surjection ker(K_5) -> Q^2, hence has rank 8 onto Mat_(2x4).
    kernel = sp.Matrix.hstack(*current_covectors.nullspace())
    restricted = pulled_next_covectors * kernel
    assert kernel.shape == (10, 8) and restricted.rank() == 2
    hidden_derivative = sp.diag(*([restricted] * 4))
    assert hidden_derivative.shape == (8, 32)
    assert hidden_derivative.rank() == 8

    print({
        "parameter_step": "B=5 -> 7",
        "stack_rank_K5_and_K7C5": stacked.rank(),
        "current_packet_identical": True,
        "current_six_minors_identical": True,
        "current_Gram_identical_positive": True,
        "actual_next_rank": actual_next["rank"],
        "rival_next_rank": rival_next["rank"],
        "hidden_fibre_output_rank": hidden_derivative.rank(),
        "actual_orbit_counterexample_claimed": False,
        "all_B_central_nonvanishing_proved": False,
        "T2_UNORIENTED_GRAM_HIDDEN_FIBRE_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
