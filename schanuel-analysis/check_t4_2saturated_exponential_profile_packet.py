#!/usr/bin/env python3
"""Bounded exact checks for the two-saturated exponential profile packet audit."""

from __future__ import annotations

import itertools
import math
import sys
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
REPORT = HERE / "T4-2SATURATED-EXPONENTIAL-PROFILE-PACKET-AUDIT.md"


def bareiss_det(matrix: list[list[int]]) -> int:
    """Exact determinant by fraction-free elimination, for small matrices."""
    n = len(matrix)
    if n == 0:
        return 1
    a = [row[:] for row in matrix]
    sign = 1
    previous = 1
    for k in range(n - 1):
        pivot = next((r for r in range(k, n) if a[r][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        value = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * value - a[i][k] * a[k][j]) // previous
        previous = value
    return sign * a[-1][-1]


def v2(value: int) -> int:
    value = abs(value)
    if value == 0:
        raise ValueError("v2(0) is not used")
    answer = 0
    while value % 2 == 0:
        answer += 1
        value //= 2
    return answer


def jet_matrix(columns: list[tuple[int, int]], rows: int) -> list[list[int]]:
    return [
        [
            0 if h < i else math.factorial(h) // math.factorial(h - i) * j ** (h - i)
            for i, j in columns
        ]
        for h in range(rows)
    ]


def profile_columns(rho: tuple[int, ...]) -> list[tuple[int, int]]:
    return [(i, j) for j, load in enumerate(rho) for i in range(load)]


def profile_delta_formula(rho: tuple[int, ...]) -> int:
    answer = 1
    for load in rho:
        for i in range(load):
            answer *= math.factorial(i)
    for j in range(len(rho)):
        for k in range(j + 1, len(rho)):
            answer *= (k - j) ** (rho[j] * rho[k])
    return answer


def rank_mod2(matrix: list[list[int]]) -> int:
    a = [[entry & 1 for entry in row] for row in matrix]
    rows = len(a)
    cols = len(a[0]) if rows else 0
    rank = 0
    for column in range(cols):
        pivot = next((r for r in range(rank, rows) if a[r][column]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        for r in range(rows):
            if r != rank and a[r][column]:
                a[r] = [x ^ y for x, y in zip(a[r], a[rank])]
        rank += 1
        if rank == rows:
            break
    return rank


def check_mod2_rank_collapse() -> None:
    for a_degree in (1, 2, 4):
        for b_degree in (1, 2, 5):
            columns = [(i, j) for j in range(b_degree + 1) for i in range(a_degree + 1)]
            for rows in range(1, 9):
                assert rank_mod2(jet_matrix(columns, rows)) == min(rows, 4)


def check_profile_determinants_and_diamonds() -> None:
    profiles = ((1, 1), (2, 1), (1, 2, 1), (2, 1, 3), (3, 2, 2))
    for rho in profiles:
        columns = profile_columns(rho)
        exact = bareiss_det(jet_matrix(columns, len(columns)))
        assert exact == profile_delta_formula(rho)

    for rho in ((2, 2), (2, 1, 3), (3, 2, 2)):
        for j, k in itertools.combinations(range(len(rho)), 2):
            if rho[j] == 0 or rho[k] == 0:
                continue
            minus_j = tuple(x - (index == j) for index, x in enumerate(rho))
            minus_k = tuple(x - (index == k) for index, x in enumerate(rho))
            minus_both = tuple(x - (index == j) - (index == k) for index, x in enumerate(rho))
            assert (
                profile_delta_formula(rho) * profile_delta_formula(minus_both)
                == (k - j) * profile_delta_formula(minus_j) * profile_delta_formula(minus_k)
            )


def check_internal_deletion_counterexample() -> None:
    rho = (2, 1, 3)
    columns = profile_columns(rho)
    matrix = jet_matrix(columns, len(columns) - 1)
    cofactors = []
    for deleted in range(len(columns)):
        minor = [[entry for c, entry in enumerate(row) if c != deleted] for row in matrix]
        cofactors.append((-1) ** deleted * bareiss_det(minor))
    assert cofactors == [-40, -16, 128, -88, 64, -16]
    content = math.gcd(*map(abs, cofactors))
    primitive = [entry // content for entry in cofactors]
    assert content == 8
    assert primitive == [-5, -2, 16, -11, 8, -2]
    top_indices = [sum(rho[: j + 1]) - 1 for j in range(len(rho))]
    assert top_indices == [1, 2, 5]
    assert all(primitive[index] % 2 == 0 for index in top_indices)
    assert [index for index, entry in enumerate(primitive) if entry % 2] == [0, 3]


def check_odd_coordinate_minor_criterion_models() -> None:
    # Ambient saturated kernel K=Z^2: odd determinant gives odd index.
    odd_packet = [[1, 0], [0, 3]]
    even_packet = [[1, 0], [0, 2]]
    assert bareiss_det(odd_packet) % 2 == 1
    assert bareiss_det(even_packet) % 2 == 0
    assert rank_mod2(odd_packet) == 2
    assert rank_mod2(even_packet) == 1

    # Unitriangular parity staircase in a larger ambient coordinate set.
    staircase = [[1, 1, 0], [0, 1, 1], [0, 0, 1]]
    assert bareiss_det(staircase) == 1
    assert rank_mod2(staircase) == 3


def check_active_exponents() -> None:
    t = Fraction(27, 20)
    b = Fraction(3, 5)
    assert 2 * t - b == Fraction(21, 10)
    assert Fraction(21, 10) > t


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "ODD_COORDINATE_MINOR_SATURATION_CRITERION:          PROVED",
        "UNITRIANGULAR_PARITY_PACKET_SUFFICIENT:             PROVED",
        "RAW_JET_MOD2_RANK_AT_ACTIVE_PARAMETERS:             4",
        "RAW_PROFILE_CIRCUIT_PARITY_PACKET:                  IMPOSSIBLE",
        "ADJACENT_PROFILE_DIAMOND:                           PROVED",
        "ACTIVE_INITIAL_PROFILE_V2_LOWER_POWER:              21/10",
        "DIAMONDS_DETERMINE_PRIMITIVE_CIRCUIT_PARITY:        FALSE",
        "ACTIVE_PRIMITIVE_PARITY_STAIRCASE:                  OPEN",
        "ACTIVE_2SATURATED_SHORT_PACKET:                     OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
        "PrimitiveSupportExchange",
    )
    for phrase in required:
        assert phrase in text, phrase


def main() -> None:
    check_mod2_rank_collapse()
    check_profile_determinants_and_diamonds()
    check_internal_deletion_counterexample()
    check_odd_coordinate_minor_criterion_models()
    check_active_exponents()
    check_report_contract()
    print("T4_2SATURATED_EXPONENTIAL_PROFILE_PACKET=PASS")
    print("ODD_COORDINATE_MINOR_CRITERION=PROVED")
    print("RAW_MOD2_RANK=4")
    print("RAW_PROFILE_PACKET=IMPOSSIBLE")
    print("PRIMITIVE_SUPPORT_EXCHANGE=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise
