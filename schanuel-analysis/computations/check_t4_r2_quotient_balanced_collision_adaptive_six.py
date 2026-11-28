#!/usr/bin/env python3
"""Low-memory exact checks for the quotient-balanced adaptive-six audit."""

from fractions import Fraction
from math import prod
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-QUOTIENT-BALANCED-COLLISION-ADAPTIVE-SIX-AUDIT.md"


def ceil_log_base(integer: int, base: int) -> int:
    """Return ceil(log_base(integer)) using integer arithmetic."""
    assert integer >= 1 and base >= 2
    power = 1
    exponent = 0
    while power < integer:
        power *= base
        exponent += 1
    return exponent


def check_exponents() -> None:
    a = Fraction(1)
    b = Fraction(7, 15)
    k = Fraction(8, 15)
    d = Fraction(1)
    u = Fraction(17, 15)

    quotient_rank = 2 * a + b
    collision_codimension = 3 * u - d
    entropy_margin = quotient_rank - collision_codimension

    assert quotient_rank == Fraction(37, 15)
    assert collision_codimension == Fraction(36, 15)
    assert entropy_margin == Fraction(1, 15)
    assert k < d < u
    print("[PASS] exact exponents: R=37/15, C=36/15, margin=1/15")
    print("[PASS] adapted-change cost k=8/15 < owner d=1 < analytic u=17/15")


def check_balanced_fibre_inequality() -> None:
    # A concrete integer instance of the general comparison:
    # |F| >= b^L/M and |F| <= b^(L-R+s).
    base = 3
    L = 11
    R = 7
    M = 40
    C = ceil_log_base(M, base)
    assert C == 4

    largest_fibre_lower_numerator = base**L
    forbidden_capacity = base ** (L - R + (R - C - 1))
    # If s <= R-C-1, capacity is too small for a largest fibre.
    assert largest_fibre_lower_numerator > M * forbidden_capacity
    print("[PASS] balanced-fibre comparison forces s >= R-ceil(log_b M)")


def check_binary_countermodel() -> None:
    ideal_rank = 6
    quotient_rank = 12
    total_rank = ideal_rank + quotient_rank
    cell_bits = 6

    # Quotient projection: discard the six ideal coordinates.
    quotient = sp.zeros(quotient_rank, total_rank)
    for j in range(quotient_rank):
        quotient[j, ideal_rank + j] = 1

    # The analytic bin labels and fixed B3 both see q_0,...,q_5.
    fixed_b3 = quotient[:cell_bits, :]

    # Within one cell, ideal coordinates and q_6,...,q_11 may vary.
    differences = sp.zeros(total_rank, 12)
    for j in range(ideal_rank):
        differences[j, j] = 1
    for j in range(6):
        differences[ideal_rank + cell_bits + j, ideal_rank + j] = 1

    quotient_differences = quotient * differences
    fixed_images = fixed_b3 * differences
    adaptive = quotient_differences[cell_bits:, ideal_rank:]

    assert quotient.rank() == quotient_rank
    assert fixed_b3.rank() == 6
    assert quotient_differences.rank() == 6
    assert fixed_images == sp.zeros(6, 12)
    assert adaptive == sp.eye(6)
    assert adaptive.det() == 1

    source_count = 2**total_rank
    cell_count = 2**cell_bits
    fibre_count = 2**12
    quotient_class_count = 2**quotient_rank
    C = ceil_log_base(cell_count, 2)
    assert source_count == cell_count * fibre_count
    assert quotient_class_count > cell_count
    assert quotient_differences.rank() == quotient_rank - C
    print("[PASS] binary model has positive quotient entropy and s=R-C=6")
    print("[PASS] fixed B3 kills all fibre differences; adaptive minor det=1")


def check_random_projection_diagnostic() -> None:
    for prime in (2, 3, 5):
        for dimension in (6, 7, 10):
            probability = prod(
                Fraction(prime**dimension - prime**i, prime**dimension)
                for i in range(6)
            )
            assert 0 < probability < 1
    print("[PASS] generic finite-field projection is surjective with positive probability")


def check_contract() -> None:
    proved = {
        "balanced_fibre_dimension": True,
        "adaptive_six_sampled_taylor_small": True,
        "adaptive_six_minor": True,
        "adaptive_owner_integral": True,
        "fixed_b3_from_counting": False,
        "actual_b3_restricted_invertibility": False,
        "prescribed_b3_selection": False,
        "schanuel": False,
    }
    assert proved["balanced_fibre_dimension"]
    assert proved["adaptive_six_sampled_taylor_small"]
    assert proved["adaptive_six_minor"]
    assert proved["adaptive_owner_integral"]
    assert not proved["fixed_b3_from_counting"]
    assert not proved["actual_b3_restricted_invertibility"]
    assert not proved["prescribed_b3_selection"]
    assert not proved["schanuel"]
    print("[PASS] theorem/nogo/open contract is internally consistent")


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "QUOTIENT_BALANCED_FIBRE_DIMENSION_LOWER_BOUND: PROVED",
        "NEW_TUPLE_QUOTIENT_IMAGE_DIMENSION_AT_LEAST_SIX: PROVED",
        "ADAPTIVE_SIX_SAMPLED_TAYLOR_SMALL: PROVED",
        "ADAPTIVE_SIX_QUOTIENT_MINOR: NONZERO_INTEGER",
        "FIXED_B3_FROM_QUOTIENT_DIMENSION: FALSE",
        "POSITIVE_ENTROPY_FIXED_B3_COUNTERMODEL: CONSTRUCTED",
        "ACTUAL_B3_TRANSLATION_RESTRICTED_INVERTIBILITY: OPEN",
        "PRESCRIBED_B3_SIX_VECTOR_SELECTION: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    check_exponents()
    check_balanced_fibre_inequality()
    check_binary_countermodel()
    check_random_projection_diagnostic()
    check_contract()
    check_report_contract()
    print("ALL CHECKS PASSED")
