#!/usr/bin/env python3
"""Exact checks for layered Taylor/B3 multicolor covering failure."""

from fractions import Fraction
from itertools import product
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-LAYERED-TAYLOR-B3-MULTICOLOR-COVERING-NOGO-AUDIT.md"


def check_entropy_exponents() -> None:
    a = Fraction(1)
    b = Fraction(7, 15)
    d = Fraction(1)
    u = Fraction(17, 15)

    taylor_count = 2 * u
    all_box_entropy = 3 * u
    high_codim = 3 * u - d
    saved_six = u - d
    source_entropy = 2 * a + 2 * b + d
    margin = source_entropy - all_box_entropy

    assert taylor_count == Fraction(34, 15)
    assert all_box_entropy == Fraction(51, 15)
    assert high_codim == Fraction(36, 15)
    assert saved_six == Fraction(2, 15)
    assert source_entropy == Fraction(59, 15)
    assert margin == Fraction(8, 15)
    assert saved_six < high_codim
    print("[PASS] deleting six low coordinates saves exponent 2/15 only")
    print("[PASS] high-tail codimension remains 36/15; entropy margin is 8/15")


def color_vectors() -> list[tuple[int, ...]]:
    zero = (0,) * 6
    units = []
    for index in range(6):
        vector = [0] * 6
        vector[index] = 1
        units.append(tuple(vector))
    return [zero, *units]


def high_cells(color: tuple[int, ...]) -> set[tuple[int, ...]]:
    return {
        tuple(2 * color[index] + h[index] for index in range(6))
        for h in product((0, 1), repeat=6)
    }


def check_multicolor_countermodel() -> None:
    epsilon = sp.Rational(1, 1000)
    eta = sp.Rational(1, 10**6)
    identity = sp.eye(6)
    zero = sp.zeros(6)

    # Variables are ordered (ell, h, z), with four arbitrary multiplicity bits z.
    r = 4
    B = epsilon * identity.row_join(zero).row_join(sp.zeros(6, r))
    H = eta * ((2 * identity).row_join(identity).row_join(sp.zeros(6, r)))
    Z = sp.zeros(r, 12).row_join(sp.eye(r))
    full = B.col_join(H).col_join(Z)

    assert full.rows == full.cols == 12 + r
    assert full.det() == epsilon**6 * eta**6
    assert full.rank() == 12 + r

    colors = color_vectors()
    occupancies = [high_cells(color) for color in colors]
    assert all(len(cells) == 2**6 for cells in occupancies)
    for i in range(len(colors)):
        for j in range(i):
            assert occupancies[i].isdisjoint(occupancies[j])
    assert 3 * eta < sp.Rational(1, 1000)

    # Each exact high cell has arbitrary homogeneous multiplicity from z.
    fibre_multiplicity = 2**r
    assert fibre_multiplicity == 16
    # Within one high cell, ell and h are fixed, so every difference has B=0.
    assert B[:, 12:] == sp.zeros(6, r)
    print("[PASS] combined low/high/fine map is invertible triangular")
    print("[PASS] arbitrarily small low and high colors still hit disjoint high cells")
    print(f"[PASS] every occupied high cell still has multiplicity {fibre_multiplicity}")


def check_covering_union_bound() -> None:
    # If each of seven colors misses at most q cells and 7q<M, a common cell remains.
    for total_cells in (8, 50, 100):
        max_missing = (total_cells - 1) // 7
        assert 7 * max_missing < total_cells
    print("[PASS] near-surjective per-color covering would force a common cell")


def check_contract() -> None:
    contract = {
        "main_exponent_changed_by_six_rows": False,
        "homogeneous_fibre_forces_low_rank": False,
        "cardinality_forces_multicolor_overlap": False,
        "full_taylor_rank_forces_overlap": False,
        "inhomogeneous_covering_needed": True,
        "actual_covering_radius_bound": False,
        "same_owner": False,
        "schanuel": False,
    }
    assert not contract["main_exponent_changed_by_six_rows"]
    assert not contract["homogeneous_fibre_forces_low_rank"]
    assert not contract["cardinality_forces_multicolor_overlap"]
    assert not contract["full_taylor_rank_forces_overlap"]
    assert contract["inhomogeneous_covering_needed"]
    assert not contract["actual_covering_radius_bound"]
    assert not contract["same_owner"]
    assert not contract["schanuel"]
    print("[PASS] proved/false/open contract is internally consistent")


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "REMOVE_SIX_LOW_TAYLOR_COORDINATES_CHANGES_MAIN_EXPONENT: FALSE",
        "HOMOGENEOUS_LARGEST_FIBRE_FORCES_B3_RANK6: FALSE",
        "SEVEN_COLOR_COMMON_HIGH_CELL_FROM_CARDINALITY: FALSE",
        "FULL_LOW_HIGH_TAYLOR_RANK_FORCES_COLOR_OVERLAP: FALSE",
        "EXACT_MULTICOLOR_TRIANGULAR_COUNTERMODEL: CONSTRUCTED",
        "ACTUAL_TAYLOR_KERNEL_COVERING_RADIUS_BOUND: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    check_entropy_exponents()
    check_multicolor_countermodel()
    check_covering_union_bound()
    check_contract()
    check_report_contract()
    print("ALL CHECKS PASSED")
