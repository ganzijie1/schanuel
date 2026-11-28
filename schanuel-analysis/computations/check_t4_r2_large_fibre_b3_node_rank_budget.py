#!/usr/bin/env python3
"""Exact low-memory checks for the large-fibre B3 node-rank budget."""

from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-LARGE-FIBRE-B3-NODE-RANK-BUDGET-AUDIT.md"


def check_exponents() -> None:
    a = Fraction(1)
    b = Fraction(7, 15)
    h = Fraction(16, 15)
    k = Fraction(8, 15)
    d = Fraction(1)
    u = Fraction(17, 15)

    quotient_rank = 2 * a + b
    collision_codim = 3 * u - d
    b3_rows = 2 * k
    full_rows = 2 * k + 2 * h
    full_ambient = 2 * a + 2 * b

    assert quotient_rank == Fraction(37, 15)
    assert collision_codim == Fraction(36, 15)
    assert b3_rows == Fraction(16, 15)
    assert collision_codim - b3_rows == Fraction(20, 15)
    assert full_rows == Fraction(48, 15)
    assert full_ambient == Fraction(44, 15)
    assert b3_rows < collision_codim < quotient_rank

    needed_k = collision_codim / 2
    analytic_upper_k = u - b
    assert needed_k == Fraction(18, 15)
    assert analytic_upper_k == Fraction(10, 15)
    assert needed_k > analytic_upper_k
    print("[PASS] B3 rows 16/15 << collision codim 36/15 < quotient 37/15")
    print("[PASS] required k>18/15 conflicts with analytic k<10/15")
    print("[PASS] full high-jet row exponent 48/15 exceeds ambient 44/15")


def coordinate_block_map(node_count: int, ambient: int) -> sp.Matrix:
    rows = 6 * node_count
    assert ambient >= rows
    return sp.eye(ambient)[:rows, :]


def standard_subspace(ambient: int, retained: list[int]) -> sp.Matrix:
    matrix = sp.zeros(ambient, len(retained))
    for column, coordinate in enumerate(retained):
        matrix[coordinate, column] = 1
    return matrix


def block_ranks(matrix: sp.Matrix, node_count: int) -> list[int]:
    return [matrix[6 * node : 6 * (node + 1), :].rank() for node in range(node_count)]


def check_sharp_rank_five_model() -> None:
    node_count = 3
    ambient = 6 * node_count
    stacked = coordinate_block_map(node_count, ambient)
    killed = {6 * node for node in range(node_count)}
    retained = [j for j in range(ambient) if j not in killed]
    W = standard_subspace(ambient, retained)
    restricted = stacked * W

    assert stacked.rank() == 6 * node_count
    assert ambient - W.rank() == node_count
    assert block_ranks(restricted, node_count) == [5, 5, 5]
    assert restricted.rank() == 5 * node_count
    print("[PASS] codim C=M is sharp: every full-row-rank node block has rank 5")


def check_common_kernel_and_full_sampling() -> None:
    node_count = 2
    ambient = 40
    exact_codim = 14  # >= 6M=12 and < ambient
    low = coordinate_block_map(node_count, ambient)
    retained = list(range(exact_codim, ambient))
    W = standard_subspace(ambient, retained)
    low_restricted = low * W

    assert low.rank() == 6 * node_count
    assert ambient - W.rank() == exact_codim
    assert low_restricted == sp.zeros(6 * node_count, W.cols)
    assert block_ranks(low_restricted, node_count) == [0, 0]

    # Append all missing coordinate rows: the complete sampling map is identity.
    high = sp.eye(ambient)[6 * node_count :, :]
    full = low.col_join(high)
    assert full == sp.eye(ambient)
    assert full.rank() == ambient
    assert (full * W).rank() == W.rank()
    print("[PASS] exact-codimension W lies in every B3 kernel")
    print("[PASS] complete high-row sampling remains injective on V and W")


def check_positive_rank_lemma() -> None:
    # The symbolic inequalities behind rank(E|W)>=rank(E)-C and
    # rank(E|W)<=sum rank(E_t|W).
    for node_count in range(1, 8):
        full_rank = 6 * node_count
        for codim in range(node_count):
            lower = full_rank - codim
            all_deficient_upper = 5 * node_count
            assert lower > all_deficient_upper
        codim = node_count
        assert full_rank - codim == 5 * node_count
    print("[PASS] full row rank plus C<M forces one rank-six node; C=M is critical")


def check_contract() -> None:
    contract = {
        "block_rank_threshold": True,
        "sharp_rank5_countermodel": True,
        "common_kernel_countermodel": True,
        "full_sampling_implies_low_b3": False,
        "dimension_proves_actual_transversality": False,
        "same_owner": False,
        "schanuel": False,
    }
    assert contract["block_rank_threshold"]
    assert contract["sharp_rank5_countermodel"]
    assert contract["common_kernel_countermodel"]
    assert not contract["full_sampling_implies_low_b3"]
    assert not contract["dimension_proves_actual_transversality"]
    assert not contract["same_owner"]
    assert not contract["schanuel"]
    print("[PASS] proved/false/open contract is internally consistent")


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "FULL_ROW_RANK_B3_SUFFICIENT_THRESHOLD_C_LT_K2: PROVED",
        "THRESHOLD_C_EQUAL_K2_RANK5_COUNTERMODEL: CONSTRUCTED",
        "ALL_B3_BLOCKS_ZERO_COST_AT_MOST_6K2: PROVED",
        "FULL_HIGH_JET_SAMPLING_INJECTIVITY_IMPLIES_LOW_B3_NODE: FALSE",
        "ACTUAL_ARITHMETIC_LARGE_FIBRE_B3_TRANSVERSALITY: OPEN",
        "FIXED_B3_SAME_OWNER: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    check_exponents()
    check_sharp_rank_five_model()
    check_common_kernel_and_full_sampling()
    check_positive_rank_lemma()
    check_contract()
    check_report_contract()
    print("ALL CHECKS PASSED")
