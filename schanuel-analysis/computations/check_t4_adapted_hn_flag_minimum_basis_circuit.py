#!/usr/bin/env python3
"""Exact finite checks for the minimum-basis adapted-flag criterion and obstruction."""

from itertools import combinations, product
from math import ceil, comb, factorial, gcd, log2
from pathlib import Path


def v2(n: int) -> int:
    assert n != 0
    n = abs(n)
    out = 0
    while n % 2 == 0:
        n //= 2
        out += 1
    return out


def falling(h: int, i: int) -> int:
    if h < i:
        return 0
    out = 1
    for a in range(i):
        out *= h - a
    return out


def det_bareiss(matrix: list[list[int]]) -> int:
    n = len(matrix)
    assert all(len(row) == n for row in matrix)
    if n == 0:
        return 1
    a = [row[:] for row in matrix]
    sign = 1
    previous = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = next((r for r in range(k + 1, n) if a[r][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        pivot_value = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot_value - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
        previous = pivot_value
        for i in range(k + 1, n):
            a[i][k] = 0
    return sign * a[-1][-1]


def jet_matrix(A: int, B: int, T: int) -> tuple[list[tuple[int, int]], list[list[int]]]:
    columns = [(i, j) for j in range(B + 1) for i in range(A + 1)]
    rows = [
        [falling(h, i) * (j ** (h - i) if h >= i else 0) for i, j in columns]
        for h in range(T)
    ]
    return columns, rows


def subdet(rows: list[list[int]], columns: tuple[int, ...] | list[int]) -> int:
    return det_bareiss([[row[c] for c in columns] for row in rows])


def primitive_circuit(rows: list[list[int]], ordered_columns: list[int]) -> list[int]:
    rank = len(rows)
    assert len(ordered_columns) == rank + 1
    local = []
    for position in range(rank + 1):
        kept = ordered_columns[:position] + ordered_columns[position + 1 :]
        local.append(((-1) ** position) * subdet(rows, kept))
    common = 0
    for value in local:
        common = gcd(common, abs(value))
    assert common
    local = [value // common for value in local]
    ambient = [0] * len(rows[0])
    for column, value in zip(ordered_columns, local):
        ambient[column] = value
    for row in rows:
        assert sum(x * y for x, y in zip(row, ambient)) == 0
    return ambient


def minimum_basis_packet(A: int, B: int, T: int) -> tuple[list[int], list[int], list[list[int]]]:
    columns, rows = jet_matrix(A, B, T)
    determinants = {}
    for basis in combinations(range(len(columns)), T):
        determinant = subdet(rows, basis)
        if determinant:
            determinants[basis] = determinant
    basis = min(determinants, key=lambda b: v2(determinants[b]))
    outside = [e for e in range(len(columns)) if e not in basis]
    circuits = []
    for e in outside:
        circuit = primitive_circuit(rows, list(basis) + [e])
        if circuit[e] < 0:
            circuit = [-x for x in circuit]
        assert circuit[e] & 1
        assert all(circuit[f] == 0 for f in outside if f != e)
        circuits.append(circuit)
    return outside, list(basis), circuits


def profile_circuit(nodes: tuple[int, ...], loads: tuple[int, ...]) -> tuple[list[int], list[int]]:
    columns = [(i, node) for node, load in zip(nodes, loads) for i in range(load)]
    T = len(columns) - 1
    rows = [
        [falling(h, i) * (node ** (h - i) if h >= i else 0) for i, node in columns]
        for h in range(T)
    ]
    raw = []
    for deleted in range(len(columns)):
        kept = [c for c in range(len(columns)) if c != deleted]
        raw.append(((-1) ** deleted) * subdet(rows, kept))
    common = 0
    for value in raw:
        common = gcd(common, abs(value))
    primitive = [value // common for value in raw]
    return raw, primitive


def main() -> None:
    # General actual-jet packet: odd pivots, bounded inverse, and mod-16 recovery.
    outside, basis, circuits = minimum_basis_packet(2, 2, 5)
    d = len(outside)
    M = max(abs(value) for circuit in circuits for value in circuit)
    for coefficients in product((-2, -1, 0, 1, 3), repeat=d):
        image = [sum(coefficients[s] * circuits[s][i] for s in range(d))
                 for i in range(len(circuits[0]))]
        assert max(map(abs, coefficients)) <= max(map(abs, image))
        assert max(map(abs, image)) <= d * M * max(map(abs, coefficients))

    source_coefficients = tuple(11 + 7 * s for s in range(d))
    target = [sum(source_coefficients[s] * circuits[s][i] for s in range(d))
              for i in range(len(circuits[0]))]
    recovered = []
    for s, e in enumerate(outside):
        pivot = circuits[s][e]
        recovered.append((target[e] * pow(pivot, -1, 16)) % 16)
    rebuilt = [sum(recovered[s] * circuits[s][i] for s in range(d))
               for i in range(len(circuits[0]))]
    assert all((x - y) % 16 == 0 for x, y in zip(target, rebuilt))

    # Same loads, consecutive versus clustered actual-node circuits.
    loads = (1, 3, 3, 3)
    consecutive_raw, consecutive_primitive = profile_circuit((0, 1, 2, 3), loads)
    clustered_raw, clustered_primitive = profile_circuit((1, 8, 16, 24), loads)
    consecutive_range = max(map(v2, consecutive_raw)) - min(map(v2, consecutive_raw))
    clustered_range = max(map(v2, clustered_raw)) - min(map(v2, clustered_raw))
    consecutive_norm = max(map(abs, consecutive_primitive))
    clustered_norm = max(map(abs, clustered_primitive))
    assert consecutive_range == 2
    assert consecutive_norm == 702
    assert clustered_range == 25
    assert clustered_norm == 60095246400

    # In the clustered circuit the odd-node top coordinate has the critical gap.
    odd_top = 0
    assert abs(clustered_primitive[odd_top]) == 1 << 25
    q = 3
    T = sum(loads) - 1
    A = max(loads) - 1
    assert v2(clustered_primitive[odd_top]) >= q * (T - A - 1)

    equal_raw, _ = profile_circuit((0, 1, 2, 3), (2, 2, 2, 2))
    equal_top = [1, 3, 5, 7]
    # Center versus endpoint top-cofactor ratio is C(3,1)^2.
    assert abs(equal_raw[equal_top[1]]) == comb(3, 1) ** 2 * abs(equal_raw[equal_top[0]])

    # Exact consecutive-balanced top-potential formula and oscillation bound.
    for m in range(2, 10):
        for r in range(1, 6):
            potentials = [
                v2(factorial(r - 1))
                + r * (v2(factorial(j)) if j >= 2 else 0)
                + r * (v2(factorial(m - 1 - j)) if m - 1 - j >= 2 else 0)
                for j in range(m)
            ]
            assert max(potentials) - min(potentials) <= 2 * r * ceil(log2(m))
            factorial_products = [factorial(j) * factorial(m - 1 - j) for j in range(m)]
            ratio = max(factorial_products) // min(factorial_products)
            assert ratio <= 2 ** (m - 1)
            center = (m - 1) // 2
            exact_cofactor_ratio = (
                factorial(m - 1)
                // (factorial(center) * factorial(m - 1 - center))
            ) ** r
            assert exact_cofactor_ratio == comb(m - 1, center) ** r

    report = (
        Path(__file__).resolve().parents[1]
        / "T4-ADAPTED-HN-FLAG-MINIMUM-BASIS-CIRCUIT-AUDIT.md"
    )
    text = report.read_text(encoding="utf-8")
    markers = (
        "MINIMUM_BASIS_PACKET_PRESERVES_MOD16:               PROVED",
        "FUNDAMENTAL_PACKET_BOUNDED_RATIONAL_INVERSE:        PROVED",
        "SHORT_MINIMUM_BASIS_FLAG_SUFFICIENT:                PROVED",
        "MINIMUM_2ADIC_BASIS_ALONE_CONTROLS_HEIGHT:          FALSE",
        "NODE_ORDERING_REPAIRS_RANK_ONE_CLUSTER_CIRCUIT:     FALSE",
        "CONSECUTIVE_BALANCED_TOP_POTENTIAL_SUBCRITICAL:     PROVED",
        "CONSECUTIVE_BALANCED_COEFFICIENT_SHORT:             FALSE",
        "ACTIVE_FULL_PRIMITIVE_CIRCUIT_CONTENT_BOUND:        OPEN",
        "ACTIVE_ADELIC_EQUILIBRIUM_PROFILE:                  OPEN",
        "ACTIVE_ADAPTED_HN_FLAG:                             OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in markers:
        assert marker in text, marker

    print("T4_ADAPTED_HN_FLAG_MINIMUM_BASIS_CIRCUIT=PASS")
    print(f"actual_packet_rank={d} packet_max_norm={M} basis={basis}")
    print(
        "consecutive=(v2_range,norm)", (consecutive_range, consecutive_norm),
        "clustered=(v2_range,norm)", (clustered_range, clustered_norm),
    )
    print("ACTIVE_ADAPTED_HN_FLAG=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
