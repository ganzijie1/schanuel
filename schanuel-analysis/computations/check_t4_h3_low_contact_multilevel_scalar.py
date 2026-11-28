"""Lightweight checks for the low-contact multilevel scalar no-go."""

from __future__ import annotations

from decimal import Decimal, getcontext
from fractions import Fraction
from math import atanh, log
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-LOW-CONTACT-MULTILEVEL-SCALAR-NOGO.md"


def gap(c: float) -> float:
    return c * atanh(c) + 0.5 * log(1.0 - c * c)


def exact_direct_sum(levels: list[tuple[int, Fraction]]) -> tuple[int, Fraction]:
    dimension = sum(item[0] for item in levels)
    contact = sum((dimension_i * rate for dimension_i, rate in levels), Fraction())
    return dimension, contact / dimension


def exact_substitution(levels: list[tuple[int, Fraction]]) -> tuple[int, Fraction]:
    dimension = 1
    rate = Fraction(1)
    for dimension_i, rate_i in levels:
        dimension *= dimension_i
        rate *= rate_i
    return dimension, rate


def check_composition_ledgers() -> None:
    levels = [(120, Fraction(1, 20)), (300, Fraction(1, 25)), (80, Fraction(1, 40))]
    dimension, rate = exact_direct_sum(levels)
    assert dimension == 500
    assert rate == Fraction(1, 25)
    assert rate <= max(item[1] for item in levels)

    tensor_dimension, tensor_rate = exact_substitution(levels)
    assert tensor_dimension == 2_880_000
    assert tensor_rate == Fraction(1, 20_000)
    assert tensor_rate <= min(item[1] for item in levels)


def check_superadditivity() -> None:
    samples = (
        (0.01, 0.02),
        (0.05, 0.07),
        (0.1, 0.2),
        (0.2, 0.3),
        (0.05, 0.1, 0.15, 0.2),
    )
    for values in samples:
        total = sum(values)
        recombination = gap(total) - sum(gap(value) for value in values)
        pair_sum = sum(
            values[i] * values[j]
            for i in range(len(values))
            for j in range(i + 1, len(values))
        )
        assert total < 1
        assert recombination >= pair_sum - 1e-14


def check_equal_mesh_limit() -> None:
    total = 0.5
    target = gap(total)
    previous = 1.0
    print("levels local_capacity global_capacity recombination")
    for levels in (2, 4, 8, 16, 32, 64, 128, 256):
        local = levels * gap(total / levels)
        assert local < previous
        previous = local
        assert target - local > 0
        print(levels, f"{local:.12f}", f"{target:.12f}", f"{target-local:.12f}")
    assert previous < 0.001
    assert target > 0.13


def check_small_contact_window() -> None:
    # A submacroscopic rate can have diverging contact and sublinear capacity,
    # but its contact fraction still tends to zero.
    getcontext().prec = 50
    for exponent in (6, 9, 12, 15):
        dimension = Decimal(10) ** exponent
        rate = dimension ** (Decimal(-1) / Decimal(3))
        contact = dimension * rate
        leading_capacity = dimension * rate * rate / 2
        assert contact > 1
        assert leading_capacity / dimension < rate
        assert rate < Decimal("0.02")
    assert rate < Decimal("0.00002")


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "SAME_CARRIER_CONTACT_LAW:                         ADDITIVE",
        "SAME_CARRIER_CAPACITY_LAW:                        G_OF_SUM_NOT_SUM_OF_G",
        "DIRECT_SUM_LOW_CONTACT_MACROSCOPIC_EFFICIENCY:    IMPOSSIBLE",
        "SUBSTITUTION_LOW_CONTACT_MACROSCOPIC_EFFICIENCY:  IMPOSSIBLE",
        "FLATTENED_SCALAR_MACROCONTACT_WITH_HEIGHT_o_Q:    IMPOSSIBLE",
        "SUBMACROSCOPIC_CONTACT_CAPACITY_WINDOW:            NOT_EXCLUDED_BUT_INSUFFICIENT",
        "SCHANUEL_PROVED:                                   FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_composition_ledgers()
    check_superadditivity()
    check_equal_mesh_limit()
    check_small_contact_window()
    check_report_contract()
    print("T4_H3_LOW_CONTACT_MULTILEVEL_SCALAR_CHECK=PASS")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
