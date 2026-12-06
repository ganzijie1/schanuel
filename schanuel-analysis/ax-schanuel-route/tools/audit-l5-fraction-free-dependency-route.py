#!/usr/bin/env python3
"""Audit the exact-certificate size for the three missing L=5 columns.

This does not claim an exact dependency.  It records the fixed block split,
an integer row scaling, a conservative Hadamard bound, and the smallest
straight-line certificate that would settle the characteristic-zero issue.
"""

from __future__ import annotations

from math import ceil, log2


L = 5
B = 2 * L + 1
Q = (8 * L * L + 11 * L + 4) // 4
RETAINED = (L + 1) ** 2 * B * B - B * B - 3
TOP = 8
ROWS = 4240
MISSING = [(5, 4, 10, value) for value in (8, 9, 10)]
TOP_COLUMNS = [(5, 5, 0, value) for value in range(TOP)]


def central_row_count(q: int) -> int:
    correction = (3 * (q // B) + 1) // 2
    return 2 * (L + q - correction) + 1


def scaled_newton_entry_log2_bound(q: int) -> float:
    """Bound log2 of an entry after multiplying row (q,n) by q!.

    For one amplitude term t, q!/(p!s!) <= 2^q q^10 and the two
    surjection counts are at most 10^(p+s) <= 10^q.  Summing the binomial
    weights in t costs at most 2^10.
    """
    return 10 + 10 * log2(max(1, q)) + q * log2(20)


def audit() -> dict:
    counts = [central_row_count(q) for q in range(Q)]
    assert sum(counts) == ROWS
    assert RETAINED == 4232
    assert RETAINED + TOP == ROWS

    # Every 4240 x 4240 bordered determinant uses all central rows.  A row
    # norm is at most sqrt(4240) times the entry bound.
    bordered_log2_bound = sum(
        central_row_count(q)
        * (scaled_newton_entry_log2_bound(q) + 0.5 * log2(ROWS))
        for q in range(Q)
    )
    bordered_bits = ceil(bordered_log2_bound)
    prime = 1_000_003
    primes_for_zero_by_bound = ceil((bordered_bits + 1) / log2(prime))

    return {
        "L": L,
        "rows": ROWS,
        "retained_non_top_columns": RETAINED,
        "top_columns_in_repaired_minor": TOP,
        "top_column_labels": TOP_COLUMNS,
        "missing_columns": MISSING,
        "schur_residual_shape": [TOP, len(MISSING)],
        "bordered_determinants_to_vanish": TOP * len(MISSING),
        "minimal_dependency_integer_coefficients": RETAINED * len(MISSING),
        "minimal_dependency_denominators": len(MISSING),
        "adjugate_quotient_integer_coefficients": TOP * ROWS,
        "conservative_bordered_determinant_bits": bordered_bits,
        "million_size_primes_for_zero_by_this_bound": primes_for_zero_by_bound,
        "exact_Q_residual_computed": False,
        "verdict": (
            "no practical fraction-free certificate without a structural "
            "block factorization or explicit dependency recurrence"
        ),
    }


if __name__ == "__main__":
    report = audit()
    assert report["schur_residual_shape"] == [8, 3]
    assert report["bordered_determinants_to_vanish"] == 24
    print(report)
    print("PASS (audit only): exact-Q certificate requirements are explicit")
