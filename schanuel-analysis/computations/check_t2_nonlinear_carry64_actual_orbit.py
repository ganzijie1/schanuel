#!/usr/bin/env python3
"""Exact actual-orbit Boolean carry audit for NonlinearCarry64."""

from __future__ import annotations

import argparse
import gc
from pathlib import Path

import sympy as sp

from check_t2_b_plus_two_augmented_transfer import (
    regular_step,
    top_graph,
    top_matrix,
)
from check_t2_twolift64_weighted_z2_frontier import rational_mod


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-NONLINEARCARRY64-ACTUAL-ORBIT-ANF-AUDIT.md"
XS = sp.Matrix([2, 14, 1, 0])
XT = sp.Matrix([0, 0, 0, 1])
GOOD_BITS = (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0)
EXPECTED_PRECISION = {
    141: (6, True, False, True),
    205: (7, False, True, True),
    269: (6, False, False, True),
    333: (8, False, True, True),
    397: (6, False, True, True),
    461: (7, False, True, True),
    525: (6, False, False, True),
    589: (9, False, True, True),
    1101: (12, False, True, True),
}


def clear_caches() -> None:
    top_graph.cache_clear()
    top_matrix.cache_clear()
    regular_step.cache_clear()
    gc.collect()


def actual_boundary_graph(B: int) -> sp.Matrix:
    """Return H=16G just before the last 32 regular layers."""
    defect_color = (B + 1) // 2
    first_color = defect_color - 32
    state = top_graph(B)
    for color in range(2, first_color):
        state = regular_step(color, 2 * (B - color + 1)) * state
    graph = state * state[:4, :].inv(method="DM")
    return 16 * graph[4:, :]


def legal_block(B: int) -> sp.Matrix:
    defect_color = (B + 1) // 2
    product = sp.eye(10)
    for color in range(defect_color - 32, defect_color):
        product = regular_step(color, 2 * (B - color + 1)) * product
    return product


def carry_layer(higher: sp.Matrix, lower: sp.Matrix, scale: int) -> sp.Matrix:
    result = (higher - lower).applyfunc(lambda value: (int(value) // scale) % 2)
    assert all(value in (0, 1) for value in result)
    return result


def coordinate_matrix(index: int) -> sp.Matrix:
    result = sp.zeros(6, 4)
    result[index // 4, index % 4] = 1
    return result


def selected_residues(
    product: sp.Matrix, H: sp.Matrix
) -> tuple[int, ...] | None:
    frame = (16 * sp.eye(4)).col_join(H)
    image = product * frame
    output = 16 * image[4:, :] * image[:4, :].inv(method="DM")
    if not all(int(sp.denom(value)) % 2 for value in output):
        return None
    selected = list(output * XS) + list(output * XT)
    return tuple(rational_mod(value, 32) for value in selected)


def selected_bits(product: sp.Matrix, H: sp.Matrix) -> tuple[int, ...]:
    """Return the coefficient of 16 in each selected residue modulo 32."""
    residues = selected_residues(product, H)
    assert residues is not None
    return tuple(value // 16 for value in residues)


def xor(*vectors: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(entries) % 2 for entries in zip(*vectors))


def v2(value: int) -> int:
    value = abs(value)
    assert value
    return (value & -value).bit_length() - 1


def audit_block(B: int, actual_only: bool = False) -> dict[str, object]:
    assert B >= 141 and (B - 13) % 64 == 0
    product = legal_block(B)
    actual = actual_boundary_graph(B)
    h5 = actual.applyfunc(lambda value: rational_mod(value, 32))
    h6 = actual.applyfunc(lambda value: rational_mod(value, 64))
    h7 = actual.applyfunc(lambda value: rational_mod(value, 128))
    first = carry_layer(h6, h5, 32)
    second = carry_layer(h7, h6, 64)
    first_support = tuple(index for index, value in enumerate(first) if value)
    second_support = tuple(index for index, value in enumerate(second) if value)

    zero_residues = selected_residues(product, h5)
    assert zero_residues is not None
    zero = tuple(value // 16 for value in zero_residues)
    singleton_residues = {} if actual_only else {
        index: selected_residues(product, h5 + 32 * coordinate_matrix(index))
        for index in first_support
    }
    singles = {
        index: tuple(value // 16 for value in residues)
        for index, residues in singleton_residues.items()
        if residues is not None
    }
    linear = {index: xor(value, zero) for index, value in singles.items()}
    quadratic: dict[tuple[int, int], tuple[int, ...]] = {}
    for position, left in enumerate(first_support):
        for right in first_support[position + 1 :]:
            if left not in singles or right not in singles:
                continue
            pair_residues = selected_residues(
                product,
                h5 + 32 * (coordinate_matrix(left) + coordinate_matrix(right)),
            )
            if pair_residues is None:
                continue
            pair = tuple(value // 16 for value in pair_residues)
            coefficient = xor(pair, singles[left], singles[right], zero)
            if any(coefficient):
                quadratic[(left, right)] = coefficient

    actual_first_residues = selected_residues(product, h6)
    actual_second_residues = selected_residues(product, h7)
    assert actual_first_residues is not None and actual_second_residues is not None
    actual_first = tuple(value // 16 for value in actual_first_residues)
    actual_second = tuple(value // 16 for value in actual_second_residues)
    result = {
        "B": B,
        "n": (B - 13) // 64,
        "nu": 6 + v2(192 * ((B - 13) // 64) ** 2 + 423 * ((B - 13) // 64) + 233),
        "first_support": first_support,
        "second_support": second_support,
        "baseline": zero,
        "baseline_residues": zero_residues,
        "actual_first": actual_first,
        "actual_first_residues": actual_first_residues,
        "actual_second": actual_second,
        "actual_second_residues": actual_second_residues,
        "linear_nonzero": tuple(index for index, value in linear.items() if any(value)),
        "legal_singletons": None if actual_only else tuple(singles),
        "illegal_singletons": None if actual_only else tuple(
            index for index in first_support if index not in singles
        ),
        "quadratic_count": None if actual_only else len(quadratic),
        "quadratic": quadratic,
    }
    if B in EXPECTED_PRECISION:
        expected_nu, good5, good6, good7 = EXPECTED_PRECISION[B]
        assert result["nu"] == expected_nu
        assert (zero == GOOD_BITS, actual_first == GOOD_BITS, actual_second == GOOD_BITS) == (
            good5, good6, good7
        )
    clear_caches()
    return result


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="ascii")
    for token in (
        "ACTUAL_ORBIT_ANCHORED_QUADRATIC_ANF: COMPUTED_FOR_LISTED_LEGAL_FACES",
        "FINITE_ACTUAL_ORBIT_TEMPLATE: PROVED_FOR_LISTED_BLOCKS_ONLY",
        "NONLINEAR_CARRY64: NOT_PROVED",
        "GRAPHCARRY64: NOT_PROVED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--blocks", nargs="*", type=int, default=[141, 205, 269])
    parser.add_argument("--actual-only", action="store_true")
    parser.add_argument("--skip-report", action="store_true")
    args = parser.parse_args()
    results = [audit_block(B, args.actual_only) for B in args.blocks]
    by_B = {result["B"]: result for result in results}
    for result in results:
        assert result["actual_second"] == GOOD_BITS
    if not args.actual_only and 141 in by_B:
        assert by_B[141]["quadratic_count"] == 0
    if not args.actual_only and 205 in by_B:
        assert by_B[205]["quadratic_count"] == 0
    if not args.actual_only and 269 in by_B:
        assert by_B[269]["quadratic_count"] > 0
        assert by_B[269]["quadratic"][(0, 5)] == (
            0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1
        )
    if not args.skip_report:
        check_report_contract()
    for result in results:
        print({
            key: value for key, value in result.items()
            if key not in ("quadratic", "baseline_residues", "actual_first_residues", "actual_second_residues")
        })


if __name__ == "__main__":
    main()
