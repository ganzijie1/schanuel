"""Exact audit of the fundamental-gauge Casoratian reduction for T2.

The identities are instances of an all-parameter telescoping proof recorded
in the companion report.  Finite sign checks are kept explicitly separate.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

import sympy as sp

from check_t2_b_plus_two_augmented_transfer import (
    augmented_connection,
    predefect_frame,
    regular_step,
    top_graph,
)
from check_t2_central_five_packet_observability import pulled_packets
from t2_defect_quotient_minor import missing_coordinate_constraints


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-FIVE-PACKET-FUNDAMENTAL-GAUGE-CASORATIAN.md"
J = sp.eye(10)[:, :4]


def regular_determinant(incoming: int) -> sp.Rational:
    e = sp.Integer(incoming)
    return sp.factor(
        e**3 * (2 * e - 1)**2 * (e**2 - e + 1)
        * (2 * e**2 - 2 * e + 1) * (3 * e**2 - 3 * e + 2)
        * (6 * e**2 - 6 * e + 1)
        / ((e - 2)**3 * (2 * e - 3)**2 * (e**2 - 3 * e + 3)
           * (2 * e**2 - 6 * e + 5) * (3 * e**2 - 9 * e + 8)
           * (6 * e**2 - 18 * e + 13))
    )


def fundamental_gauge(B: int) -> tuple[sp.Matrix, sp.Rational]:
    """Return F_B and its proved nonzero determinant product."""
    top = top_graph(B)
    shear = sp.eye(10)
    shear[4:, :4] = top[4:, :]
    assert shear * J == top and shear.det() == 1

    gauge = shear
    determinant = sp.Integer(1)
    defect_color = (B + 1) // 2
    for color in range(2, defect_color):
        incoming = 2 * (B - color + 1)
        step = regular_step(color, incoming)
        assert sp.factor(step.det() - regular_determinant(incoming)) == 0
        gauge = step * gauge
        determinant *= regular_determinant(incoming)
    determinant = sp.factor(determinant)
    assert sp.factor(gauge.det() - determinant) == 0
    assert determinant > 0
    return gauge, determinant


def local_plane(B: int) -> sp.Matrix:
    constraints, _ = missing_coordinate_constraints(B)
    gauge, _ = fundamental_gauge(B)
    return constraints * gauge


def casoratian(B: int) -> sp.Matrix:
    return sp.Matrix.vstack(*[local_plane(B + 2 * offset)
                              for offset in range(5)])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--deep", action="store_true")
    args = parser.parse_args()

    text = REPORT.read_text(encoding="utf-8")
    flat = re.sub(r"\s+", " ", text)
    for anchor in (
        "FUNDAMENTAL-GAUGE REDUCTION PROVED; CASORATIAN NONZERO OPEN",
        "C_B=F_(B+2) F_B^(-1)",
        "mathcal L_B J",
        "strict exact counterexample",
    ):
        assert anchor in flat

    maximum = 10 if args.deep else 8
    observed_signs = {}
    for B in range(5, maximum + 1):
        gauge, determinant = fundamental_gauge(B)
        next_gauge, _ = fundamental_gauge(B + 2)
        connection = augmented_connection(B)
        assert connection * gauge == next_gauge
        assert connection == next_gauge * gauge.inv(method="DM")

        observation, _ = pulled_packets(B, 5)
        reduced = casoratian(B)
        assert observation * gauge == reduced
        assert sp.factor(
            observation.det(method="domain-ge")
            - reduced.det(method="domain-ge") / determinant
        ) == 0

        actual = predefect_frame(B)
        assert actual == gauge * J
        assert observation * actual == reduced * J
        assert (reduced[:2, :] * J).rank() == 2

        signs = tuple(
            int(sp.sign(reduced[:2 * horizon, :2 * horizon].det(
                method="domain-ge")))
            for horizon in range(1, 6)
        )
        assert all(signs)
        observed_signs[B] = signs

    expected = {
        5: (1, 1, -1, -1, 1),
        6: (1, -1, 1, -1, 1),
        7: (-1, -1, -1, 1, -1),
        8: (-1, -1, 1, 1, 1),
        9: (1, -1, 1, -1, -1),
        10: (1, -1, 1, -1, 1),
    }
    assert observed_signs == {B: expected[B] for B in range(5, maximum + 1)}
    assert expected[5] != expected[7] != expected[9]
    assert expected[6] != expected[8]

    print({
        "exact_identity_window": (5, maximum),
        "fundamental_gauge_cocycle_checked": True,
        "observability_to_Casoratian_checked": True,
        "actual_orbit_to_first_four_columns_checked": True,
        "finite_leading_block_signs": observed_signs,
        "fixed_parity_sign_pattern_refuted": True,
        "all_B_Casoratian_nonzero_proved": False,
        "T2_FUNDAMENTAL_GAUGE_CASORATIAN": "PASS",
    })


if __name__ == "__main__":
    main()
