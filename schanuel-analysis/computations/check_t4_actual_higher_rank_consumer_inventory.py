#!/usr/bin/env python3
"""Exact inventory checks for actual-T4 higher-rank consumers."""

from __future__ import annotations

from fractions import Fraction
from math import factorial
from pathlib import Path

import sympy as sp

from check_afrec_actual_roy_ski_primitive_return import (
    check_literal_packet,
    smith_diagonal,
)
from check_afrec_hidden_lowering_leading_matrix import packet_rows
from check_t4_actual_simulated_multiplicity_packet import check_window
from check_t4_actual_multinode_vandermonde_return import (
    check_actual_rank,
    vandermonde,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ACTUAL-HIGHER-RANK-CONSUMER-INVENTORY-AUDIT.md"


def check_scalar_and_multinode() -> None:
    # The literal packet has growing source/target rank, while the declared
    # actual evaluation has one Smith factor for every tested window.
    for q in range(5):
        record = check_window(q)
        assert record["graded_rank"] == q + 1
        assert record["packet_smith"] == [3] * (q + 1)
        assert record["evaluated_smith"] == [3]

    # The existing multinode construction is genuinely alternating, but its
    # coefficient return carries the exact Vandermonde determinant.
    for rank in range(2, 6):
        record = check_actual_rank(rank)
        nodes = record["nodes"]
        det_v = abs(int(vandermonde(nodes, rank).det()))
        assert det_v == record["return_denominator"]
        assert det_v > 1

    t0 = Fraction(6, 5)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)
    assert 3 * s1 == Fraction(99, 50) > u
    assert t0 + s1 == Fraction(93, 50) > u
    assert min(u / 3, u - t0) == Fraction(3, 20)


def check_afrec_type_boundary() -> None:
    # Reuse the exact Smith/deletion audit, then inspect the literal labels.
    check_literal_packet()
    monomials, rows, labels, polynomials = packet_rows()
    active = [j for j in range(len(monomials)) if any(row[j] for row in rows)]
    chart = sp.Matrix(
        [[rows[source][target] for source in range(len(rows))] for target in active]
    )
    assert chart.shape == (22, 53)
    assert chart.rank() == 18
    assert all(len(label) == 4 for label in labels)
    assert all(sum(monomial) == 4 for monomial in (monomials[j] for j in active))
    assert len(polynomials) == 53
    for coordinate in range(22):
        boundary = chart.copy()
        boundary.row_del(coordinate)
        assert boundary.rank() == 18
    assert smith_diagonal(chart) == [
        1, 1, 1, 3, 3, 3, 3, 3, 9, 9, 9, 9, 9, 18, 54, 54, 54, 54
    ]

    # A fixed rank-18 target cannot receive a growing independent packet.
    assert 19 > chart.rank()


def check_consecutive_resultant_benchmark() -> None:
    # Even the best transparent integer benchmark has nontrivial resultant
    # return: SNF(V_0,...,r-1)=(0!,1!,...,r-1!).
    for rank in range(2, 8):
        vander = vandermonde(list(range(rank)), rank)
        assert abs(int(vander.det())) == sp.prod(factorial(i) for i in range(rank))


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "EXISTING_SAME_OBJECT_HIGH_RANK_CONSUMER: NONE",
        "AFREC_53_TO_22_DIRECT_USE: NOT_TYPED_AND_IMPOSSIBLE_LABEL_PRESERVING",
        "T2_EXTERIOR_CHAIN_CONSUMER_RANK: ONE",
        "MULTINODE_COMMONROY_RESULTANT_CONSUMER: OPEN",
        "GradedAlternatingRoyConsumer(N,p,q,r)",
        "analytic_rows",
        "smith_owner",
        "weighted_map",
        "net_inequality",
        "SCHANUEL_PROVED: FALSE",
        "Masullo manuscript is not used",
    ):
        assert anchor in text, anchor

    t2 = (ROOT / "T2-ACTUAL-EXTERIOR-DETERMINANT-LINE-CHAIN.md").read_text(
        encoding="utf-8"
    )
    assert "det S_top(B) -> wedge^4 X_pre" in t2
    assert "->[beta_B] Q" in t2
    assert "L_top=Q tau_B" in t2

    bridge = (ROOT / "SELECTED-ROY-AFREC-T4-SAME-OBJECT-BRIDGE-AUDIT.md").read_text(
        encoding="utf-8"
    )
    assert "direct fixed-packet AFREC -> T4 same-object bridge       IMPOSSIBLE" in bridge


def main() -> None:
    check_scalar_and_multinode()
    check_afrec_type_boundary()
    check_consecutive_resultant_benchmark()
    check_report_contract()
    print("actual T4 higher-rank consumer inventory: PASS")
    print("existing same-object growing alternating consumer: NONE")
    print("minimal open provider: GradedAlternatingRoyConsumer")


if __name__ == "__main__":
    main()
