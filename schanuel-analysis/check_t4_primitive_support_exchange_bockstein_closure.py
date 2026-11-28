#!/usr/bin/env python3
"""Exact small checks for primitive support exchange and Bockstein closure."""

from __future__ import annotations

import itertools
import math
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
REPORT = HERE / "T4-PRIMITIVE-SUPPORT-EXCHANGE-BOCKSTEIN-CLOSURE-AUDIT.md"
A_DEGREE = 1
B_DEGREE = 6
ORDER = 10
DIMENSION = 14


def bareiss_det(matrix: list[list[int]]) -> int:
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


def rank_mod2(vectors: list[list[int]]) -> int:
    if not vectors:
        return 0
    matrix = [[entry & 1 for entry in vector] for vector in vectors]
    rank = 0
    for column in range(len(matrix[0])):
        pivot = next((r for r in range(rank, len(matrix)) if matrix[r][column]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        for r in range(len(matrix)):
            if r != rank and matrix[r][column]:
                matrix[r] = [x ^ y for x, y in zip(matrix[r], matrix[rank])]
        rank += 1
        if rank == len(matrix):
            break
    return rank


def columns_for(profile: tuple[int, ...]) -> list[tuple[int, int]]:
    return [(i, j) for j, load in enumerate(profile) for i in range(load)]


def jet_row(columns: list[tuple[int, int]], h: int) -> list[int]:
    return [
        0 if h < i else math.factorial(h) // math.factorial(h - i) * j ** (h - i)
        for i, j in columns
    ]


def primitive_profile(profile: tuple[int, ...], ambient_degree: int = A_DEGREE) -> tuple[list[int], int]:
    """Return ambient primitive circuit and positive next-jet normalization C."""
    size = sum(profile)
    order = size - 1
    columns = columns_for(profile)
    matrix = [jet_row(columns, h) for h in range(order)]
    cofactors = []
    for deleted in range(size):
        minor = [[entry for c, entry in enumerate(row) if c != deleted] for row in matrix]
        cofactors.append((-1) ** deleted * bareiss_det(minor))
    content = math.gcd(*map(abs, cofactors))
    local = [entry // content for entry in cofactors]
    next_jet = sum(x * y for x, y in zip(jet_row(columns, order), local))
    if next_jet < 0:
        local = [-x for x in local]
        next_jet = -next_jet
    ambient = [0] * ((ambient_degree + 1) * len(profile))
    for value, (i, j) in zip(local, columns):
        ambient[j * (ambient_degree + 1) + i] = value
    return ambient, next_jet


def apply_shifted_derivative(vector: list[int], nodes: int, degree: int, shift: int) -> list[int]:
    answer = [0] * len(vector)
    for j in range(nodes):
        for i in range(degree + 1):
            value = (j - shift) * vector[j * (degree + 1) + i]
            if i + 1 <= degree:
                value += (i + 1) * vector[j * (degree + 1) + i + 1]
            answer[j * (degree + 1) + i] = value
    return answer


def all_profiles() -> list[tuple[int, ...]]:
    return [
        profile
        for profile in itertools.product(range(A_DEGREE + 2), repeat=B_DEGREE + 1)
        if sum(profile) == ORDER + 1
    ]


def check_bounded_minimality() -> None:
    """Exclude all earlier cases in the declared (D,A,B,T) scan."""
    cases = sorted(
        ((a + 1) * (b + 1), a, b)
        for a in range(1, 5)
        for b in range(1, 8)
        if (a + 1) * (b + 1) < DIMENSION
    )
    for dimension, a_degree, b_degree in cases:
        for order in range(b_degree + 1, dimension):
            profiles = [
                profile
                for profile in itertools.product(range(a_degree + 2), repeat=b_degree + 1)
                if sum(profile) == order + 1
            ]
            if len(profiles) < dimension - order:
                continue
            vectors = [primitive_profile(profile, ambient_degree=a_degree)[0] for profile in profiles]
            assert rank_mod2(vectors) == dimension - order, (a_degree, b_degree, order)


def check_profile_span_and_counterexample() -> dict[tuple[int, ...], list[int]]:
    profiles = all_profiles()
    assert len(profiles) == 77
    circuits = {profile: primitive_profile(profile)[0] for profile in profiles}

    expected_patterns = {
        "00001000000010",
        "00100000001000",
        "10000000100000",
        "10001000100010",
    }
    patterns = {"".join(str(entry & 1) for entry in vector) for vector in circuits.values()}
    assert patterns == expected_patterns
    assert rank_mod2(list(circuits.values())) == 3

    rational_profiles = (
        (0, 1, 2, 2, 2, 2, 2),
        (0, 2, 1, 2, 2, 2, 2),
        (1, 0, 2, 2, 2, 2, 2),
        (2, 0, 1, 2, 2, 2, 2),
    )
    rational_packet = [circuits[p] for p in rational_profiles]
    rational_minor = [[rational_packet[c][row] for c in range(4)] for row in (0, 1, 2, 3)]
    assert bareiss_det(rational_minor) == 1800

    # Every adjacent integral half-sum/half-difference stays in profile parity span.
    base_rank = 3
    for index, alpha in enumerate(profiles):
        for beta in profiles[index + 1:]:
            if sum(abs(a - b) for a, b in zip(alpha, beta)) != 2:
                continue
            for sign in (1, -1):
                combined = [x + sign * y for x, y in zip(circuits[alpha], circuits[beta])]
                if all(entry % 2 == 0 for entry in combined):
                    half = [entry // 2 for entry in combined]
                    assert rank_mod2(list(circuits.values()) + [half]) == base_rank
    return circuits


def check_global_half_repair(circuits: dict[tuple[int, ...], list[int]]) -> None:
    alpha = (0, 1, 2, 2, 2, 2, 2)
    beta = (2, 0, 1, 2, 2, 2, 2)
    combined = [x + y for x, y in zip(circuits[alpha], circuits[beta])]
    assert all(entry % 2 == 0 for entry in combined)
    half = [entry // 2 for entry in combined]
    assert half == [
        -12, -5, 3, 0, 800, 75, 8700, 4600, -300, 11025,
        -8063, 4620, -1128, 265,
    ]

    packet_profiles = (
        (0, 1, 2, 2, 2, 2, 2),
        (0, 2, 1, 2, 2, 2, 2),
        (1, 0, 2, 2, 2, 2, 2),
    )
    packet = [circuits[p] for p in packet_profiles] + [half]
    repaired_minor = [[packet[c][row] for c in range(4)] for row in (0, 1, 2, 4)]
    assert bareiss_det(repaired_minor) == -276625
    assert rank_mod2(packet) == 4


def check_adjacent_transport() -> None:
    # Bounded profiles with five nodes and cap three exhibit both multiplier parities.
    examples = (
        ((0, 3, 3, 3, 3), 0, 32),
        ((1, 2, 3, 3, 3), 1, 3),
    )
    for sigma, node, expected_multiplier in examples:
        upper = list(sigma)
        upper[node] += 1
        upper = tuple(upper)
        q_lower, c_lower = primitive_profile(sigma, ambient_degree=2)
        q_upper, c_upper = primitive_profile(upper, ambient_degree=2)
        assert c_upper % c_lower == 0
        multiplier = c_upper // c_lower
        assert multiplier == expected_multiplier
        left = apply_shifted_derivative(q_upper, len(sigma), 2, node)
        right = [multiplier * entry for entry in q_lower]
        assert left == right


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "ADJACENT_PRIMITIVE_SUPPORT_EXCHANGE_STAIRCASE:      FALSE",
        "FINITE_PROFILE_RATIONAL_SPAN_IN_COUNTEREXAMPLE:     PROVED",
        "FINITE_PROFILE_MOD2_SPAN_IN_COUNTEREXAMPLE:         3_OF_4",
        "SINGLE_ADJACENT_HALF_EXCHANGE_REPAIRS_EXAMPLE:      FALSE",
        "BOCKSTEIN_CLOSURE_EQUALS_2SATURATION:               PROVED",
        "ONE_STEP_GLOBAL_HALF_SUM_REPAIRS_EXAMPLE:           PROVED",
        "REPAIRED_PACKET_ODD_COORDINATE_MINOR:               PROVED",
        "ACTIVE_UNIFORM_2SATURATION_DEPTH:                   OPEN",
        "HEREDITARY_ALL_HN_BOCKSTEIN_PACKET:                 OPEN",
        "BOST_ALL_HN_PROFILE_PACKET_SUPPLIED:                FALSE",
        "SCHANUEL_PROVED:                                    FALSE",
        "PrimitiveSupportBocksteinClosure",
        "HereditaryBocksteinPacket",
    )
    for phrase in required:
        assert phrase in text, phrase


def main() -> None:
    check_bounded_minimality()
    circuits = check_profile_span_and_counterexample()
    check_global_half_repair(circuits)
    check_adjacent_transport()
    check_report_contract()
    print("T4_PRIMITIVE_SUPPORT_EXCHANGE_BOCKSTEIN_CLOSURE=PASS")
    print("PROFILE_RATIONAL_RANK=4")
    print("PROFILE_MOD2_RANK=3")
    print("LOCAL_ADJACENT_STAIRCASE=FALSE")
    print("GLOBAL_BOCKSTEIN_REPAIR_DEPTH=1")
    print("HEREDITARY_ALL_HN_PACKET=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise
