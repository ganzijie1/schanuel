#!/usr/bin/env python3
"""Exact finite audit of the minimum-2-adic-basis circuit packet."""

from __future__ import annotations

from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MINIMUM-2ADIC-BASIS-FUNDAMENTAL-CIRCUIT-PACKET.md"


def falling(h: int, i: int) -> int:
    if h < i:
        return 0
    out = 1
    for k in range(i):
        out *= h - k
    return out


def v2(n: int) -> int:
    assert n
    n = abs(n)
    out = 0
    while n % 2 == 0:
        out += 1
        n //= 2
    return out


def rank_mod2(rows: list[list[int]]) -> int:
    a = [[x & 1 for x in row] for row in rows]
    rank = 0
    for column in range(len(a[0])):
        pivot = next((r for r in range(rank, len(a)) if a[r][column]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        for r in range(len(a)):
            if r != rank and a[r][column]:
                a[r] = [x ^ y for x, y in zip(a[r], a[rank])]
        rank += 1
    return rank


def main() -> None:
    A, B, T = 2, 2, 5
    columns = [(i, j) for j in range(B + 1) for i in range(A + 1)]
    rows = [[falling(h, i) * (j ** (h - i) if h >= i else 0) for i, j in columns]
            for h in range(T)]
    J = sp.Matrix(rows)
    assert J.rank() == T
    assert rank_mod2(rows) == 4

    determinants: dict[tuple[int, ...], int] = {}
    for basis in combinations(range(len(columns)), T):
        determinant = int(J[:, basis].det())
        if determinant:
            determinants[basis] = determinant
    assert determinants
    assert all(value % 2 == 0 for value in determinants.values())

    basis = min(determinants, key=lambda item: v2(determinants[item]))
    base_set = set(basis)
    base_det = determinants[basis]
    outside = [e for e in range(len(columns)) if e not in base_set]
    circuits: list[list[int]] = []

    for e in outside:
        raw = [0] * len(columns)
        raw[e] = base_det
        for position, b in enumerate(basis):
            exchanged = list(basis)
            exchanged[position] = e
            # Cramer's sign is fixed by directly solving the one-dimensional relation.
            trial_columns = list(basis) + [e]
            kernel = J[:, trial_columns].nullspace()
            assert len(kernel) == 1
            vector = kernel[0]
            scale = sp.ilcm(*[term.q for term in vector])
            integral = [int(term * scale) for term in vector]
            common = 0
            for term in integral:
                common = gcd(common, abs(term))
            integral = [term // common for term in integral]
            if integral[-1] < 0:
                integral = [-term for term in integral]
            raw = [0] * len(columns)
            for index, value in zip(trial_columns, integral):
                raw[index] = value
            break
        assert all(value == 0 for value in J * sp.Matrix(raw))
        assert raw[e] & 1
        circuits.append(raw)

    outside_block = [[circuit[e] for e in outside] for circuit in circuits]
    assert all(outside_block[r][c] == 0 for r in range(len(outside))
               for c in range(len(outside)) if r != c)
    assert all(outside_block[i][i] & 1 for i in range(len(outside)))
    assert rank_mod2(circuits) == len(columns) - T

    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "MINIMUM_2ADIC_BASIS_EXISTS:                         PROVED",
        "FUNDAMENTAL_CIRCUIT_DISTINGUISHED_PIVOTS_ODD:       PROVED",
        "FUNDAMENTAL_CIRCUIT_PACKET_ODD_SATURATION:          PROVED",
        "HEREDITARY_2SATURATED_FRAME_EXISTENCE:              PROVED",
        "PRIMITIVE_SUPPORT_EXCHANGE_REQUIRED_FOR_EXISTENCE:  FALSE",
        "ROY_METRIZED_MINIMUM_BASIS:                         OPEN",
        "COHERENT_METRIZED_HN_FRAME:                         OPEN",
        "ACTIVE_MARKED_SHORT_PACKET:                         OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text, marker

    print("T4_MINIMUM_2ADIC_BASIS_FUNDAMENTAL_CIRCUIT_PACKET=PASS")
    print(f"shape={T}x{len(columns)}, raw_mod2_rank=4, kernel_rank={len(outside)}")
    print(f"minimum_v2={v2(base_det)}, odd_pivot_rank={rank_mod2(circuits)}")
    print("ROY_METRIZED_MINIMUM_BASIS=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
