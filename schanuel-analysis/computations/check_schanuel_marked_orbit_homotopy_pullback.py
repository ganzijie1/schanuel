"""Finite coupled-pullback check for the MOHP architecture."""

from __future__ import annotations

from math import gcd, lcm
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "SCHANUEL-MARKED-ORBIT-HOMOTOPY-PULLBACK.md"


def element_order(pair: tuple[int, int]) -> int:
    x, y = pair
    order_x = 16 // gcd(16, x)
    order_y = 4 // gcd(4, y)
    return lcm(order_x, order_y)


def main() -> None:
    pullback = [
        (x, y)
        for x in range(16)
        for y in range(4)
        if x % 2 == y % 2
    ]
    assert len(pullback) == 32
    assert (1, 1) in pullback
    assert element_order((1, 1)) == 16
    assert {x % 2 for x, _ in pullback} == {0, 1}
    assert {y % 2 for _, y in pullback} == {0, 1}
    assert all(x % 2 == y % 2 for x, y in pullback)

    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "MARKED_ORBIT_HOMOTOPY_PULLBACK_DEFINED: TRUE",
        "COMMON_MARK_LIFT_IFF_ORBIT_IMAGES_AGREE: PROVED",
        "MOHP_DETERMINANT_LINE_FORMULA: PROVED",
        "Z16_Z4_OVER_Z2_COUPLED_PULLBACK_RETAINS_ORDER16: TRUE",
        "ACTUAL_HASSE_TO_ORBIT_MAP_f: OPEN",
        "ACTUAL_ROY_TO_ORBIT_MAP_g: OPEN",
        "NONZERO_COMMON_ANALYTIC_MARK: OPEN",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text

    print("SCHANUEL_MARKED_ORBIT_HOMOTOPY_PULLBACK=PASS")
    print("FINITE_PULLBACK_ORDER=32")
    print("COUPLED_MARK_ORDER=16")
    print("ACTUAL_PREQUOTIENT_MAPS=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
