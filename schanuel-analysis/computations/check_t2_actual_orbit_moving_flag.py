#!/usr/bin/env python3
"""Low-memory moving-Smith-flag diagnostics on the actual cap orbit."""

from __future__ import annotations

import argparse
import gc
import itertools
from pathlib import Path

import sympy as sp

from check_t2_actual_orbit_projected_carry import boundary_state, graph_data
from check_t2_b_plus_two_augmented_transfer import regular_step, top_graph, top_matrix
from check_t2_nonlinear_carry64_actual_orbit import XS, XT, legal_block
from check_t2_nonlinear_carry64_actual_orbit import GOOD_BITS, selected_bits
from check_t2_twolift64_weighted_z2_frontier import rational_mod, v2


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-ACTUAL-ORBIT-MOVING-SMITH-FLAG-AUDIT.md"


def valuation(value: sp.Expr) -> int:
    assert value != 0
    return v2(int(sp.numer(value))) - v2(int(sp.denom(value)))


def normalized_residue(value: sp.Expr, minimum: int, modulus: int = 8) -> int:
    scaled = value * sp.Rational(1, 2**minimum) if minimum >= 0 else value * 2 ** (-minimum)
    assert valuation(scaled) >= 0
    return rational_mod(scaled, modulus)


def compound_initial(matrix: sp.Matrix, degree: int) -> dict[str, object]:
    rows = tuple(itertools.combinations(range(matrix.rows), degree))
    columns = tuple(itertools.combinations(range(matrix.cols), degree))
    minors: dict[tuple[tuple[int, ...], tuple[int, ...]], sp.Expr] = {}
    values = []
    for row_set in rows:
        for column_set in columns:
            value = matrix.extract(row_set, column_set).det(method="domain-ge")
            if value:
                minors[(row_set, column_set)] = value
                values.append(valuation(value))
    minimum = min(values)
    initial = {
        key: normalized_residue(value, minimum)
        for key, value in minors.items()
        if valuation(value) == minimum
    }
    return {
        "valuation": minimum,
        "support": tuple(initial),
        "residues_mod8": tuple(initial.items()),
    }


def primitive_plucker(matrix: sp.Matrix, degree: int, modulus: int = 32) -> tuple[int, ...]:
    """Projective normalized compound coordinates, preserving zeros."""
    rows = tuple(itertools.combinations(range(matrix.rows), degree))
    columns = tuple(itertools.combinations(range(matrix.cols), degree))
    values = [
        matrix.extract(row_set, column_set).det(method="domain-ge")
        for row_set in rows for column_set in columns
    ]
    minimum = min(valuation(value) for value in values if value)
    return tuple(
        0 if value == 0 else normalized_residue(value, minimum, modulus)
        for value in values
    )


def projective_normalize(values: tuple[int, ...], modulus: int) -> tuple[int, ...]:
    """Normalize by the first unit; valid for the projective states used here."""
    pivot = next(value for value in values if value % 2)
    inverse = pow(pivot, -1, modulus)
    return tuple((value * inverse) % modulus for value in values)


def clear_caches() -> None:
    top_graph.cache_clear()
    top_matrix.cache_clear()
    regular_step.cache_clear()
    gc.collect()


def matrix_residue(matrix: sp.Matrix, modulus: int) -> tuple[int, ...]:
    return tuple(rational_mod(value, modulus) for value in matrix)


def audit_block(
    B: int, include_graph: bool = True, include_compounds: bool = True
) -> dict[str, object]:
    top, graph = graph_data(boundary_state(B))
    directions = XS.row_join(XT)
    result = {
        "B": B,
        "n": (B - 13) // 64,
        "selected_mod32": matrix_residue(graph * directions, 32),
        "selected_mod128": matrix_residue(graph * directions, 128),
    }
    if include_compounds:
        result["top_initial_compounds"] = {
            degree: compound_initial(top, degree) for degree in (1, 2, 3, 4)
        }
    if include_graph:
        graph_frame = (16 * sp.eye(4)).col_join(graph)
        result["graph_plucker_mod32"] = primitive_plucker(graph_frame, 4)
        product = legal_block(B)
        top_action = 16 * product[:4, :4] + product[:4, 4:] * graph
        inverse = top_action.inv(method="DM") * directions
        closure = directions.row_join(inverse)
        result["inverse_closure_rank"] = closure.rank()
        raw_inverse_plucker = primitive_plucker(inverse, 2)
        result["inverse_plane_plucker_mod32"] = projective_normalize(
            raw_inverse_plucker, 32
        )
        result["inverse_plane_plucker_mod16"] = projective_normalize(
            tuple(value % 16 for value in raw_inverse_plucker), 16
        )
        graph128 = graph.applyfunc(lambda value: rational_mod(value, 128))
        result["final_selected_bits"] = selected_bits(product, graph128)
    clear_caches()
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--blocks", nargs="*", type=int, default=[141, 205, 269, 333, 397])
    parser.add_argument("--skip-graph", action="store_true")
    parser.add_argument("--selected-only", action="store_true")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()
    results = [
        audit_block(B, not args.skip_graph and not args.selected_only, not args.selected_only)
        for B in args.blocks
    ]
    if args.verbose:
        for result in results:
            print(result)
        return
    for result in results:
        if args.selected_only:
            print({
                "B": result["B"],
                "selected_mod32": result["selected_mod32"],
                "selected_mod128": result["selected_mod128"],
            })
            continue
        compounds = result["top_initial_compounds"]
        print({
            "B": result["B"],
            "valuations": tuple(compounds[k]["valuation"] for k in (1, 2, 3, 4)),
            "support_sizes": tuple(len(compounds[k]["support"]) for k in (1, 2, 3, 4)),
            "residues_mod8": tuple(compounds[k]["residues_mod8"] for k in (1, 2, 3, 4)),
            "graph_plucker_nonzero": None if args.skip_graph else sum(
                value != 0 for value in result["graph_plucker_mod32"]
            ),
            "inverse_closure_rank": None if args.skip_graph else result["inverse_closure_rank"],
            "inverse_plane_plucker_mod32": None if args.skip_graph else result["inverse_plane_plucker_mod32"],
            "inverse_plane_plucker_mod16": None if args.skip_graph else result["inverse_plane_plucker_mod16"],
            "final_selected_bits": None if args.skip_graph else result["final_selected_bits"],
        })
    if not args.skip_graph and not args.selected_only:
        for left, right in zip(results, results[1:]):
            a = left["graph_plucker_mod32"]
            b = right["graph_plucker_mod32"]
            print({
                "pair": (left["B"], right["B"]),
                "graph_plucker_equal_mod32": a == b,
                "different_coordinates": sum(x != y for x, y in zip(a, b)),
            })

    if args.blocks == [141, 205, 269, 333, 397] and not args.skip_graph and not args.selected_only:
        by_B = {result["B"]: result for result in results}
        stable = (8, 10, 10, 10, 14, 1)
        expected_lifts = {
            205: (8, 10, 10, 26, 30, 1),
            269: (8, 26, 10, 10, 30, 1),
            333: (8, 10, 10, 10, 30, 1),
            397: (8, 26, 10, 26, 30, 1),
        }
        selected32 = (0, 0, 0, 0, 0, 0, 0, 0, 0, 16, 0, 0)
        for B in (205, 269, 333, 397):
            assert by_B[B]["inverse_closure_rank"] == 4
            assert by_B[B]["inverse_plane_plucker_mod16"] == stable
            assert by_B[B]["inverse_plane_plucker_mod32"] == expected_lifts[B]
            assert by_B[B]["selected_mod32"] == selected32
            assert by_B[B]["final_selected_bits"] == GOOD_BITS
        assert by_B[205]["inverse_plane_plucker_mod16"] == by_B[269]["inverse_plane_plucker_mod16"]
        assert by_B[269]["inverse_plane_plucker_mod32"] != by_B[333]["inverse_plane_plucker_mod32"]
        text = REPORT.read_text(encoding="ascii")
        for token in (
            "ACTUAL_INVERSE_PLANE_MOD16_FIXED_ON_WINDOW: PROVED_FOR_LISTED_BLOCKS_ONLY",
            "MOD16_FLAG_TO_NEXT_MOD32_DETERMINISTIC: REFUTED",
            "ACTUAL_SELECTED_HX_MOD32_FIXED_ON_WINDOW: PROVED_FOR_LISTED_BLOCKS_ONLY",
            "ACTUAL_ORBIT_MOVING_FLAG_MOD32_RECURRENCE: NOT_PROVED",
            "GRAPHCARRY64: NOT_PROVED",
            "SCHANUEL_PROVED: FALSE",
        ):
            assert token in text, token
        print({
            "moving_flag_mod16": stable,
            "four_distinct_mod32_lifts": tuple(expected_lifts.values()),
            "mod16_to_next_mod32_deterministic": False,
            "all_parameter_statement": False,
            "T2_ACTUAL_ORBIT_MOVING_SMITH_FLAG_AUDIT": "PASS",
        })


if __name__ == "__main__":
    main()
