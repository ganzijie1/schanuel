#!/usr/bin/env python3
"""Exact audit of the T2 fraction-free multilevel 2-adic state.

All universal conclusions checked here are algebraic identities.  The 2-adic
depth scan is explicitly finite and is never promoted to an all-B theorem.
"""

from __future__ import annotations

import argparse
import gc
from functools import reduce
from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp

from check_t2_b_plus_two_augmented_transfer import (
    augmented_connection,
    predefect_frame,
    regular_step,
    top_graph,
    top_matrix,
)
from check_t2_central_five_packet_observability import pulled_packets
from check_t2_hermite_bezout_uniform_selector_conditional import (
    saturated_subspace_basis,
)
from t2_defect_quotient_minor import missing_coordinate_constraints
from t2_local_mode_pair_determinant import selected_mode_block


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-FRACTION-FREE-MULTILEVEL-2ADIC-STATE.md"
PAIRS = tuple(combinations(range(4), 2))


def primitive_split(matrix: sp.MatrixBase) -> tuple[sp.Rational, sp.Matrix]:
    denominator = reduce(sp.ilcm, (sp.denom(value) for value in matrix), 1)
    integers = [int(denominator * value) for value in matrix]
    content = reduce(gcd, (abs(value) for value in integers), 0)
    primitive = sp.Matrix(matrix.rows, matrix.cols, [
        value // content for value in integers
    ])
    scalar = sp.Rational(content, denominator)
    assert matrix == scalar * primitive
    assert reduce(gcd, (abs(int(value)) for value in primitive), 0) == 1
    return scalar, primitive


def v2(integer: int) -> int:
    value = abs(int(integer))
    if value == 0:
        return 10**9
    return (value & -value).bit_length() - 1


def clear_caches() -> None:
    top_graph.cache_clear()
    top_matrix.cache_clear()
    regular_step.cache_clear()
    gc.collect()


def pairing_depth(B: int) -> int:
    frame = predefect_frame(B)
    constraints, _ = missing_coordinate_constraints(B)
    plane = saturated_subspace_basis(frame)
    covectors = saturated_subspace_basis(constraints.T)
    pairing = covectors.T * plane
    minors = [int(pairing[:, [i, j]].det()) for i, j in PAIRS]
    assert any(minors)
    result = min(v2(value) for value in minors)
    clear_caches()
    return result


def saturated_packet(B: int) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix]:
    frame = predefect_frame(B)
    constraints, _ = missing_coordinate_constraints(B)
    plane = saturated_subspace_basis(frame)
    covectors = saturated_subspace_basis(constraints.T)
    pairing = covectors.T * plane
    clear_caches()
    return plane, covectors, pairing


def modulo(matrix: sp.MatrixBase, modulus: int) -> sp.Matrix:
    return matrix.applyfunc(lambda value: int(value) % modulus)


def check_color_gauge_identity() -> None:
    c, m = sp.symbols("c m", nonzero=True)
    column_weights = (0, 1, 2, 3, -1, 0, 1, 2, 3, 2)
    row_weights = tuple(
        output_degree - output_jet
        for output_degree in range(5)
        for output_jet in range(4)
    )
    D = sp.diag(*[c**weight for weight in column_weights])
    E = sp.diag(*[c**weight for weight in row_weights])
    block_identity = selected_mode_block(c, m) - E * selected_mode_block(1, m) * D
    assert block_identity.applyfunc(sp.expand) == sp.zeros(20, 10)

    # Regression instances of the induced regular-step conjugacy.
    for color, mode in ((2, 8), (3, 10), (5, 14)):
        gauge = sp.diag(*[sp.Integer(color)**w for w in column_weights])
        assert sp.simplify(
            regular_step(color, mode)
            - gauge.inv() * regular_step(1, mode) * gauge
        ) == sp.zeros(10)
    clear_caches()


def check_fixed_modulus_nonclosure() -> None:
    S13, C13, P13 = saturated_packet(13)
    S37, C37, P37 = saturated_packet(37)
    _, C17, P17 = saturated_packet(17)
    _, C41, P41 = saturated_packet(41)
    assert modulo(S13, 2) == modulo(S37, 2)
    assert modulo(C13, 2) == modulo(C37, 2)
    assert modulo(P13, 2) == modulo(P37, 2)
    assert modulo(P17, 2) != modulo(P41, 2)
    assert modulo(C17, 2) != modulo(C41, 2)

    _, _, P129 = saturated_packet(129)
    _, _, P21 = saturated_packet(21)
    _, _, P133 = saturated_packet(133)
    assert modulo(P17, 4) == modulo(P129, 4)
    assert modulo(P21, 4) != modulo(P133, 4)


def check_fraction_free_update(B: int) -> None:
    frame = predefect_frame(B)
    connection = augmented_connection(B)
    next_frame = predefect_frame(B + 2)
    v, X = primitive_split(frame)
    a, N = primitive_split(connection)
    product = N * X
    g = reduce(gcd, (abs(int(value)) for value in product), 0)
    next_X = product / g
    next_v = v * a * g
    expected_v, expected_X = primitive_split(next_frame)
    assert next_v == expected_v and next_X == expected_X

    constraints, _ = missing_coordinate_constraints(B)
    k, Y = primitive_split(constraints)
    packet = constraints * frame
    integer_packet = Y * X
    for i, j in PAIRS:
        assert sp.cancel(
            packet[:, [i, j]].det()
            - (k * v) ** 2 * integer_packet[:, [i, j]].det()
        ) == 0
    clear_caches()


def check_packet_no_go(offset: int) -> None:
    B = 5
    frame = predefect_frame(B)
    K, _ = missing_coordinate_constraints(B)
    ambient = sp.eye(10)
    for step in range(0, offset, 2):
        ambient = augmented_connection(B + step) * ambient
    future, _ = missing_coordinate_constraints(B + offset)
    L = future * ambient
    assert K.rank() == L.rank() == 2
    assert K.col_join(L).rank() == 4

    z = sp.Matrix([4797, -2056, 155, 0, 0, 0, 0, 0, 0, 0])
    assert K * z == sp.zeros(2, 1)
    assert L * z != sp.zeros(2, 1)
    changed = frame.copy()
    changed[:, 0] += z
    assert changed.rank() == 4
    assert K * changed == K * frame
    assert L * changed != L * frame
    clear_caches()


def check_five_packet_minimality() -> None:
    ranks = [pulled_packets(5, count)[0].rank() for count in range(1, 7)]
    assert ranks == [2, 4, 6, 8, 10, 10]


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="ascii")
    for token in (
        "AMBIENT_FRACTION_FREE_RECURSION: PROVED",
        "SIX_MINOR_B_PLUS_2_CLOSURE: REFUTED",
        "SIX_MINOR_B_PLUS_4_CLOSURE: REFUTED",
        "B5_MINIMAL_CONSECUTIVE_PACKET_COUNT: 5",
        "NAIVE_S_C_MOD2_B_PLUS_4_STATE: REFUTED",
        "PAIRING_PACKET_MOD4_B_PLUS_4_STATE: REFUTED",
        "TWO_LIFT_64: NOT_PROVED",
        "RESIDUE_FIVE_UNIT_ALLB: NOT_PROVED",
        "TWO_ADIC_CENTRAL_UNIT_ALLB: NOT_PROVED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--deep", action="store_true")
    args = parser.parse_args()

    for B in (5, 6):
        check_fraction_free_update(B)
    check_packet_no_go(2)
    check_packet_no_go(4)
    check_five_packet_minimality()
    check_color_gauge_identity()
    check_fixed_modulus_nonclosure()

    values = list(range(5, 81)) if args.deep else [5, 6, 7, 13, 21, 35, 37, 46, 69, 73]
    depths = {B: pairing_depth(B) for B in values}
    if args.deep:
        assert max(depths.values()) == 6
        residue = list(range(5, 126, 8))
        residue_depths = {B: pairing_depth(B) for B in residue}
        assert set(residue_depths.values()) == {0}
    else:
        assert depths == {
            5: 0, 6: 3, 7: 5, 13: 0, 21: 0,
            35: 6, 37: 0, 46: 4, 69: 0, 73: 1,
        }
        residue_depths = {B: depths[B] for B in (5, 13, 21, 37, 69)}

    check_report_contract()
    print({
        "fraction_free_update_checked": (5, 6),
        "minor_packet_closure_refuted_offsets": (2, 4),
        "B5_observation_prefix_ranks": (2, 4, 6, 8, 10, 10),
        "local_color_gauge_identity": True,
        "canonical_S_C_mod2_state_closed": False,
        "pairing_packet_mod4_state_closed": False,
        "finite_depths": depths,
        "finite_residue_5_mod_8_depths": residue_depths,
        "residue_5_mod_8_all_B_proved": False,
        "two_adic_central_unit_all_B_proved": False,
        "T2_FRACTION_FREE_MULTILEVEL_2ADIC_STATE": "PASS",
    })


if __name__ == "__main__":
    main()
