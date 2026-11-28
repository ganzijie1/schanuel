"""Checks for active-box origin-filter capacity."""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]


def origin_matrix(A: int, B: int) -> sp.Matrix:
    dimension = (A + 1) * (B + 1)
    return sp.Matrix(
        dimension,
        dimension,
        lambda h, col: (
            0
            if col % (A + 1) > h
            else sp.factorial(h)
            // sp.factorial(h - col % (A + 1))
            * (col // (A + 1)) ** (h - col % (A + 1))
        ),
    )


def main() -> None:
    for A in range(0, 5):
        for B in range(0, 5):
            matrix = origin_matrix(A, B)
            assert matrix.rank() == (A + 1) * (B + 1)

    a_power = Fraction(6, 5)
    b_power = Fraction(3, 5)
    t_power = Fraction(27, 20)
    minimum_w_power = t_power - a_power
    assert minimum_w_power == Fraction(3, 20)
    assert minimum_w_power < b_power
    assert t_power > a_power
    assert a_power + minimum_w_power == t_power

    report = (ROOT / "T4-ACTIVE-BOX-FILTERED-TEMPLATE-CAPACITY-AUDIT.md").read_text(
        encoding="utf-8"
    )
    for token in (
        "QR_FITS_ACTIVE_ROY_BOX_AT_DEPTH_TN:                  FALSE",
        "FIXED_W_DEGREE_TWO_CAN_REACH_ACTIVE_DEPTH:           FALSE",
        "CONFLUENT_ORDER_CAPACITY:                            (A+1)(b+1)-1",
        "MINIMUM_ACTIVE_W_DEGREE_EXPONENT:                    3/20",
        "GROWING_W_HERMITE_PADE_CAPACITY_AVAILABLE:           TRUE",
        "GROWING_W_STABLE_RELATIVE_SMITH_MARK:                OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert token in report, token

    print("T4_ACTIVE_BOX_FILTERED_TEMPLATE_CAPACITY=PASS")
    print("QR_ACTIVE_BOX_COMPATIBLE=FALSE")
    print("MINIMUM_W_DEGREE_POWER=3/20; ALLOWED=3/5")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
