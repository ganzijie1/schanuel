#!/usr/bin/env python3
"""Light checks for the explicit perfect-system height/parity audit."""

from __future__ import annotations

import sys
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
REPORT = HERE / "T4-EXPLICIT-EXPONENTIAL-PERFECT-SYSTEM-PARITY-AUDIT.md"


def residues_of_sublattice(columns: tuple[tuple[int, int], ...], radius: int = 4) -> set[tuple[int, int]]:
    """Enumerate mod-2 images of a rank-two lattice in a bounded exact model."""
    images: set[tuple[int, int]] = set()
    for a in range(-radius, radius + 1):
        for b in range(-radius, radius + 1):
            x = a * columns[0][0] + b * columns[1][0]
            y = a * columns[0][1] + b * columns[1][1]
            images.add((x % 2, y % 2))
    return images


def check_exponents() -> None:
    a = Fraction(6, 5)
    b = Fraction(3, 5)
    t = Fraction(27, 20)
    d = a + b

    direct_profile = 2 * t
    full_kernel_main = 2 * t - d
    full_kernel_secondary = a + t - d

    assert direct_profile == Fraction(27, 10)
    assert full_kernel_main == Fraction(9, 10)
    assert full_kernel_secondary == Fraction(3, 4)
    assert full_kernel_main < 1 < direct_profile
    assert d > t


def check_odd_saturation_transfer_and_even_failure() -> None:
    # The columns generate a sublattice of Z^2 with determinant 3 (odd).
    odd_index = ((1, 0), (0, 3))
    assert residues_of_sublattice(odd_index) == {
        (0, 0), (0, 1), (1, 0), (1, 1)
    }

    # Determinant 2: the second parity coordinate is lost.
    even_index = ((1, 0), (0, 2))
    assert residues_of_sublattice(even_index) == {(0, 0), (1, 0)}


def check_marked_fibre_toy_model() -> None:
    # Kernel of [M,1,0] contains (0,0,1), but x0 odd forces |x1|>=M.
    for m in (3, 17, 101):
        homogeneous_short = (0, 0, 1)
        marked = (1, -m, 0)
        assert m * homogeneous_short[0] + homogeneous_short[1] == 0
        assert m * marked[0] + marked[1] == 0
        assert marked[0] % 2 == 1
        assert max(abs(x) for x in marked) >= m


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "MAHLER_RATIONAL_PROFILE_PERFECTNESS:              PROVED",
        "PROFILE_INTEGRAL_COFACTOR_CONSTRUCTION:           PROVED",
        "DIRECT_PROFILE_LOG_HEIGHT_POWER:                  27/10",
        "FULL_KERNEL_HOMOGENEOUS_LOG_HEIGHT_POWER:         9/10",
        "EXPLICIT_CIRCUIT_LATTICE_ODD_SATURATION:          OPEN",
        "EXPLICIT_SHORT_PARITY_HIT_(0,0,1):                OPEN",
        "REQUESTED_EXPLICIT_MARKED_COLLECTION:             NOT PROVED",
        "SCHANUEL_PROVED:                                  FALSE",
        "OddSaturation",
        "MarkedShortness",
        "2-saturated profile packet",
    )
    for phrase in required:
        assert phrase in text, phrase

    forbidden = (
        "Mahler perfectness proves odd saturation",
        "rational spanning implies integral saturation",
        "SCHANUEL_PROVED:                                  TRUE",
    )
    for phrase in forbidden:
        assert phrase not in text, phrase


def main() -> None:
    check_exponents()
    check_odd_saturation_transfer_and_even_failure()
    check_marked_fibre_toy_model()
    check_report_contract()
    print("T4_EXPLICIT_EXPONENTIAL_PERFECT_SYSTEM_PARITY=PASS")
    print("DIRECT_PROFILE_LOG_HEIGHT_POWER=27/10")
    print("FULL_KERNEL_HOMOGENEOUS_LOG_HEIGHT_POWER=9/10")
    print("ODD_SATURATION_AND_MARKED_SHORTNESS=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise
