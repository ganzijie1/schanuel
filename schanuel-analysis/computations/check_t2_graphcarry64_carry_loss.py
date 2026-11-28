#!/usr/bin/env python3
"""Exact carry-loss and Smith-gap audit for the GraphCarry64 route."""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t2_b_plus_two_augmented_transfer import (
    regular_step,
)
from check_t2_fraction_free_multilevel_2adic_state import primitive_split
from check_t2_twolift64_weighted_z2_frontier import rational_mod, v2


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-GRAPHCARRY64-CARRY-LOSS-AUDIT.md"
XS = sp.Matrix([2, 14, 1, 0])
XT = sp.Matrix([0, 0, 0, 1])
TARGET_T = (0, 0, 0, 0, 16, 0)


def actual_boundary_graph() -> sp.Matrix:
    """Return H=16G just before color 71 in the B=205 chain."""
    B = 205
    # predefect_frame is already at color 103.  Reconstruct the earlier
    # boundary directly from the top to avoid inverting the long tail.
    from check_t2_b_plus_two_augmented_transfer import top_graph

    state = top_graph(B)
    for color in range(2, 71):
        state = regular_step(color, 2 * (B - color + 1)) * state
    graph = state * state[:4, :].inv(method="DM")
    return 16 * graph[4:, :]


def legal_block() -> sp.Matrix:
    B = 205
    product = sp.eye(10)
    for color in range(71, 103):
        product = regular_step(color, 2 * (B - color + 1)) * product
    return product


def graph_image(product: sp.Matrix, H: sp.Matrix) -> sp.Matrix:
    frame = (16 * sp.eye(4)).col_join(H)
    image = product * frame
    result = 16 * image[4:, :] * image[:4, :].inv(method="DM")
    assert all(int(sp.denom(value)) % 2 for value in result)
    return result.applyfunc(lambda value: rational_mod(value, 32))


def selected_residue(H: sp.Matrix) -> tuple[tuple[int, ...], tuple[int, ...]]:
    source = tuple(int(value) % 32 for value in H * XS)
    target = tuple(int(value) % 32 for value in H * XT)
    return source, target


def check_carry_loss(product: sp.Matrix, actual: sp.Matrix) -> None:
    residues = {
        exponent: actual.applyfunc(
            lambda value: rational_mod(value, 2**exponent)
        )
        for exponent in (5, 6, 7)
    }
    outputs = {
        exponent: graph_image(product, residue)
        for exponent, residue in residues.items()
    }

    expected = sp.Matrix([
        [24, 8, 0, 0],
        [0, 0, 0, 0],
        [16, 16, 0, 0],
        [24, 4, 24, 0],
        [24, 8, 0, 16],
        [13, 15, 20, 0],
    ])
    assert outputs[7] == expected
    assert outputs[6] != expected
    assert outputs[5] != expected

    source7, target7 = selected_residue(outputs[7])
    source6, target6 = selected_residue(outputs[6])
    source5, target5 = selected_residue(outputs[5])
    assert source7 == (0,) * 6 and target7 == TARGET_T
    assert source6 == (0,) * 6 and target6 == TARGET_T
    assert (source5, target5) != ((0,) * 6, TARGET_T)

    lifted = residues[7].copy()
    lifted[1, 2] += 32
    assert (lifted - residues[7]).applyfunc(lambda value: int(value) % 32) == sp.zeros(6, 4)
    lifted_output = graph_image(product, lifted)
    lifted_source, lifted_target = selected_residue(lifted_output)
    assert lifted_target == TARGET_T
    assert lifted_source == (0, 0, 0, 0, 0, 16)
    assert lifted_output != outputs[7]


def check_smith_profile(product: sp.Matrix) -> None:
    scalar, primitive = primitive_split(product)
    scalar_valuation = v2(int(sp.numer(scalar))) - v2(int(sp.denom(scalar)))
    assert scalar_valuation == -108
    smith = smith_normal_form(primitive, domain=ZZ)
    valuations = tuple(v2(int(smith[index, index])) for index in range(10))
    assert valuations == (0, 67, 104, 108, 108, 108, 110, 112, 161, 202)
    slopes = tuple(value + scalar_valuation for value in valuations)
    assert slopes == (-108, -41, -4, 0, 0, 0, 2, 4, 53, 94)
    assert slopes[3] == slopes[4]


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="ascii")
    for token in (
        "GRAPH_MOD32_32STEP_CLOSED: REFUTED",
        "GRAPHCARRY_TARGET_MOD32_32STEP_CLOSED: REFUTED",
        "STRICT_GR4_SMITH_CONTRACTION_ON_LEGAL_BLOCK: REFUTED",
        "CARRY_QUOTIENT64: NOT_PROVED",
        "GRAPHCARRY64: NOT_PROVED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    product = legal_block()
    actual = actual_boundary_graph()
    check_carry_loss(product, actual)
    check_smith_profile(product)
    check_report_contract()
    print({
        "legal_block": "B=205, colors 71..102",
        "graph_mod32_state_closed": False,
        "GraphCarry_target_mod32_state_closed": False,
        "actual_target_precision_sufficient_on_this_block": 6,
        "complete_graph_precision_sufficient_on_this_block": 7,
        "normalized_smith_slopes": (-108, -41, -4, 0, 0, 0, 2, 4, 53, 94),
        "strict_Gr4_Smith_contraction": False,
        "GraphCarry64_proved": False,
        "T2_GRAPHCARRY64_CARRY_LOSS_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
