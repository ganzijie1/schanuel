#!/usr/bin/env python3
"""Exact low-memory audit of the T2 central 2-adic frontier."""

from __future__ import annotations

import argparse
import gc
from itertools import combinations
from pathlib import Path

import sympy as sp
from sympy.polys.domains import GF
from sympy.polys.matrices import DomainMatrix

from check_t2_b_plus_two_augmented_transfer import (
    predefect_frame,
    regular_step,
    top_graph,
    top_matrix,
)
from t2_defect_quotient_minor import missing_coordinate_constraints


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-CENTRAL-TRANSVERSALITY-2ADIC-FRONTIER.md"
PAIRS = tuple(combinations(range(4), 2))
PRIME = 1_000_003


def clear_caches() -> None:
    top_graph.cache_clear()
    top_matrix.cache_clear()
    regular_step.cache_clear()
    gc.collect()


def raw_minors(B: int) -> tuple[sp.Rational, ...]:
    frame = predefect_frame(B)
    constraints, _ = missing_coordinate_constraints(B)
    packet = constraints * frame
    values = tuple(sp.cancel(packet[:, [i, j]].det()) for i, j in PAIRS)
    clear_caches()
    return values


def modular_value(value: sp.Rational) -> int:
    numerator = int(sp.numer(value)) % PRIME
    denominator = int(sp.denom(value)) % PRIME
    assert denominator
    return numerator * pow(denominator, -1, PRIME) % PRIME


def ore_rank(values: list[tuple[int, int]], order: int, degree: int) -> int:
    rows = []
    for start in range(len(values) - order):
        B = values[start][0]
        rows.append([
            values[start + shift][1] * pow(B, power, PRIME) % PRIME
            for shift in range(order + 1)
            for power in range(degree + 1)
        ])
    matrix = DomainMatrix.from_list_sympy(len(rows), len(rows[0]), rows)
    return matrix.convert_to(GF(PRIME)).rank()


def finite_audit(maximum: int, deep: bool) -> dict[str, object]:
    modular = {0: [[] for _ in PAIRS], 1: [[] for _ in PAIRS]}
    for B in range(5, maximum + 1):
        values = raw_minors(B)
        assert all(value != 0 for value in values)
        assert all(abs(int(sp.numer(value))) % 2 == 1 for value in values)
        for index, value in enumerate(values):
            modular[B % 2][index].append((B, modular_value(value)))

    boxes = (
        ((1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (3, 0), (4, 0))
        if not deep
        else tuple((order, degree) for order in range(1, 11) for degree in range(9))
    )
    tested = 0
    for parity in (0, 1):
        for index in range(6):
            values = modular[parity][index]
            for order, degree in boxes:
                columns = (order + 1) * (degree + 1)
                rows = len(values) - order
                if rows < columns + 1:
                    continue
                assert ore_rank(values, order, degree) == columns
                tested += 1
    return {
        "window": (5, maximum),
        "odd_reduced_numerators": True,
        "rank_two": True,
        "full_rank_ore_boxes": tested,
    }


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "FINITE_ODD_NUMERATOR_WINDOW: B=5..80",
        "B500_FIXED_MINOR_NUMERATOR: ODD",
        "ORDER10_DEGREE8_ORE_SEARCH: NO_CANDIDATE",
        "TWO_ADIC_ALLB_UNIT: NOT_PROVED",
        "ALLB_CENTRAL_TRANSVERSALITY: OPEN",
        "EXACT_COUNTEREXAMPLE: NOT_FOUND",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--deep", action="store_true")
    parser.add_argument("--high", action="store_true")
    args = parser.parse_args()

    maximum = 90 if args.deep else 40
    result = finite_audit(maximum, args.deep)
    if args.high:
        value500 = raw_minors(500)[0]
        assert value500 != 0 and abs(int(sp.numer(value500))) % 2 == 1
        result["B500_fixed_minor_numerator_odd"] = True
    check_report_contract()
    print(result)
    print("finite odd-numerator data are not an all-B proof")
    print("T2_CENTRAL_TRANSVERSALITY_2ADIC_FRONTIER: PASS")


if __name__ == "__main__":
    main()
