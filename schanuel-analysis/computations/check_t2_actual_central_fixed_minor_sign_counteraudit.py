"""Exact low-memory counteraudit of the T2 fixed-minor sign target.

The counterexamples are exact rational computations.  Finite rank checks are
kept explicitly separate from the refutation of the universal sign claim.
"""

from __future__ import annotations

from itertools import combinations
from pathlib import Path

import sympy as sp

from check_t2_actual_central_fixed_minor_recurrence_audit import datum
from check_t2_b_plus_two_augmented_transfer import predefect_frame
from t2_defect_quotient_minor import missing_coordinate_constraints


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-ACTUAL-CENTRAL-FIXED-MINOR-SIGN-COUNTERAUDIT.md"
PAIRS = tuple(combinations(range(4), 2))


def fast_packet(B: int) -> dict[str, object]:
    """Canonical graph packet via the exact nonlocal plane frame."""
    frame = predefect_frame(B)
    top = frame[:4, :]
    assert top.det() != 0
    graph_frame = frame * top.inv(method="DM")
    assert graph_frame[:4, :] == sp.eye(4)
    constraints, _ = missing_coordinate_constraints(B)
    pulled = constraints * graph_frame
    minors = tuple(sp.cancel(pulled[:, pair].det()) for pair in PAIRS)
    gram = sp.cancel((pulled * pulled.T).det())
    assert sp.cancel(gram - sum(value**2 for value in minors)) == 0
    a, b = pulled[0, 0], pulled[0, 1]
    c, d = pulled[1, 0], pulled[1, 1]
    sign = sp.Integer(1 if B % 2 else -1)
    normalized = (sign * a, -sign * b, sign * c, -sign * d)
    return {
        "B": B,
        "minor": minors[0],
        "minor_signs": tuple(sp.sign(value) for value in minors),
        "all_minors_nonzero": all(value != 0 for value in minors),
        "rank": pulled.rank(),
        "gram_positive": gram > 0,
        "normalized_signs": tuple(sp.sign(value) for value in normalized),
    }


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "FIXED-SIGN CERTIFICATE: REFUTED; CENTRAL NONVANISHING: OPEN",
        "Pi_55<0, Pi_56<0",
        "UnorientedCentralGram",
        "ProjectiveMinorCover",
        "G_B := det(P_B P_B^T)",
        "never promotes the finite",
    ):
        assert anchor in text

    # Exact calibration against the original RREF implementation.  The high
    # order computation then uses the algebraically identical final graph
    # normalization, avoiding repeated expensive RREFs.
    for B in range(5, 9):
        assert fast_packet(B)["minor"] == datum(B)["minor"]

    cone = {B: fast_packet(B) for B in (35, 36, 37, 38, 39, 40)}
    assert cone[35]["normalized_signs"] == (1, 1, 1, 1)
    assert cone[36]["normalized_signs"] == (1, 1, 1, 1)
    assert cone[37]["normalized_signs"] == (-1, 1, -1, 1)
    assert cone[38]["normalized_signs"] == (1, 1, 1, 1)
    assert cone[39]["normalized_signs"] == (-1, 1, -1, 1)
    assert cone[40]["normalized_signs"] == (-1, 1, -1, 1)
    assert all(packet["minor"] < 0 for packet in cone.values())

    boundary = {B: fast_packet(B) for B in (55, 56, 57, 58)}
    assert boundary[55]["minor"] < 0 and boundary[56]["minor"] < 0
    assert boundary[57]["minor"] > 0 and boundary[58]["minor"] > 0
    assert boundary[55]["minor_signs"] == (-1, -1, -1, 1, -1, -1)
    assert boundary[56]["minor_signs"] == (-1, -1, -1, 1, -1, -1)
    assert boundary[57]["minor_signs"] == (1, 1, 1, -1, 1, 1)
    assert boundary[58]["minor_signs"] == (1, 1, 1, -1, 1, 1)

    # These points were held out from locating the first observed sign change.
    held_out = {B: fast_packet(B) for B in (59, 60, 61, 62)}
    assert all(packet["minor"] > 0 for packet in held_out.values())
    assert all(
        packet["minor_signs"] == (1, 1, 1, -1, 1, 1)
        for B, packet in held_out.items() if B < 62
    )
    assert held_out[62]["minor_signs"] == (1, -1, 1, -1, 1, 1)

    finite = tuple(cone.values()) + tuple(boundary.values()) + tuple(held_out.values())
    assert all(packet["rank"] == 2 for packet in finite)
    assert all(packet["all_minors_nonzero"] for packet in finite)
    assert all(packet["gram_positive"] for packet in finite)

    print({
        "exact_counterexamples": {
            "positive_quadrant_normalization": 37,
            "odd_fixed_negative_sign": 57,
            "even_fixed_negative_sign": 58,
            "Pi_55_and_Pi_56_sign": "negative by the exact square-factor identity",
        },
        "held_out_exact_values": tuple(held_out),
        "held_out_fixed_minor_positive": True,
        "finite_rank_two_only": True,
        "all_B_central_nonvanishing_proved": False,
        "replacement": "det(P_B P_B^T)=sum of six squared minors",
        "T2_FIXED_MINOR_SIGN_COUNTERAUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
