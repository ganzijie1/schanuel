#!/usr/bin/env python3
"""Exact actual-orbit B -> B+64 comparison for ProjectedCarry."""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t2_b_plus_two_augmented_transfer import regular_step, top_graph
from check_t2_nonlinear_carry64_actual_orbit import (
    GOOD_BITS,
    legal_block,
    selected_bits,
)
from check_t2_twolift64_weighted_z2_frontier import rational_mod, v2


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-ACTUAL-ORBIT-PROJECTED-CARRY-AUDIT.md"
BLOCKS = (141, 205, 269, 333)
EXPECTED_TOP_SLOPES = {
    141: (-114, -44, 1, 1),
    205: (-220, -88, -1, 1),
    269: (-326, -129, -1, 1),
    333: (-437, -176, -2, 1),
}
EXPECTED_COMPARISON_SLOPES = {
    (141, 205): (-216, -83, 39, 108),
    (205, 269): (-320, -124, 83, 214),
    (269, 333): (-431, -171, 123, 320),
}


def valuation(value: sp.Expr) -> int:
    return v2(int(sp.numer(value))) - v2(int(sp.denom(value)))


def smith_slopes(matrix: sp.Matrix) -> tuple[int, ...]:
    denominator = sp.ilcm(*[sp.denom(value) for value in matrix])
    integral = matrix * denominator
    smith = smith_normal_form(integral, domain=ZZ)
    shift = v2(int(denominator))
    return tuple(valuation(smith[index, index]) - shift for index in range(4))


def boundary_state(B: int) -> sp.Matrix:
    """Canonical four-frame just before the final 32 regular layers."""
    first_color = (B + 1) // 2 - 32
    state = top_graph(B)
    for color in range(2, first_color):
        state = regular_step(color, 2 * (B - color + 1)) * state
    return state


def graph_data(state: sp.Matrix) -> tuple[sp.Matrix, sp.Matrix]:
    top = state[:4, :]
    graph = 16 * state[4:, :] * top.inv(method="DM")
    assert all(int(sp.denom(value)) % 2 for value in graph)
    return top, graph


def check_blocks() -> dict[str, object]:
    data: dict[int, tuple[sp.Matrix, sp.Matrix]] = {}
    top_profiles = {}
    selected = {}
    for B in BLOCKS:
        top, graph = graph_data(boundary_state(B))
        profile = smith_slopes(top)
        assert profile == EXPECTED_TOP_SLOPES[B]
        top_profiles[B] = profile
        graph128 = graph.applyfunc(lambda value: rational_mod(value, 128))
        readout = selected_bits(legal_block(B), graph128)
        assert readout == GOOD_BITS
        selected[B] = readout
        data[B] = (top, graph)

    comparisons = {}
    for left, right in zip(BLOCKS, BLOCKS[1:]):
        left_top, left_graph = data[left]
        right_top, right_graph = data[right]
        comparison = right_top * left_top.inv(method="DM")
        slopes = smith_slopes(comparison)
        assert slopes == EXPECTED_COMPARISON_SLOPES[(left, right)]
        assert sum(slopes) == valuation(comparison.det(method="domain-ge"))
        difference_rank = (right_graph - left_graph).rank()
        assert difference_rank == 4
        assert any(
            rational_mod(x, 128) != rational_mod(y, 128)
            for x, y in zip(right_graph, left_graph)
        )
        comparisons[(left, right)] = {
            "smith_slopes": slopes,
            "spread": slopes[-1] - slopes[0],
            "graph_difference_rank": difference_rank,
        }

    return {
        "top_smith_slopes": top_profiles,
        "canonical_frame_comparisons": comparisons,
        "selected_mod32_after_exact_32_layer_block": selected,
    }


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="ascii")
    for token in (
        "ACTUAL_ORBIT_FIRST_DIFFERENCE_RANK_LE_3: REFUTED",
        "ACTUAL_ORBIT_SCALAR_UNIT_TOP_NORMALIZATION: REFUTED",
        "ACTUAL_ORBIT_H_MOD128_PERIOD_ONE: REFUTED",
        "ACTUAL_ORBIT_PROJECTEDCARRY128: NOT_PROVED",
        "ACTUAL_ORBIT_PROJECTEDCARRY128: NOT_REFUTED",
        "GRAPHCARRY64: NOT_PROVED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    result = check_blocks()
    check_report_contract()
    print({
        **result,
        "bounded_exact_window": BLOCKS,
        "all_parameter_recurrence_proved": False,
        "GraphCarry64_proved": False,
        "T2_ACTUAL_ORBIT_PROJECTED_CARRY_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
