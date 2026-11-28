#!/usr/bin/env python3
"""Exact checks for an actual-jet hereditary forced-basis tau obstruction."""

from math import comb, factorial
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
    if i > h:
        return 0
    out = 1
    for a in range(i):
        out *= h - a
    return out


def stirling2(n: int, k: int) -> int:
    if n < 0 or k < 0 or k > n:
        return 0
    table = [[0] * (k + 1) for _ in range(n + 1)]
    table[0][0] = 1
    for a in range(1, n + 1):
        for b in range(1, min(a, k) + 1):
            table[a][b] = table[a - 1][b - 1] + b * table[a - 1][b]
    return table[n][k]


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
            assert pivot is not None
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
    return sign * a[n - 1][n - 1]


def jet_entry(h: int, i: int, node: int) -> int:
    return falling(h, i) * (node ** (h - i) if h >= i else 0)


def confluent_det(nodes: tuple[int, ...], loads: tuple[int, ...]) -> int:
    out = 1
    for load in loads:
        for i in range(load):
            out *= factorial(i)
    for a in range(len(nodes)):
        for b in range(a + 1, len(nodes)):
            out *= (nodes[b] - nodes[a]) ** (loads[a] * loads[b])
    return out


def profile_columns(nodes: tuple[int, ...], loads: tuple[int, ...]) -> list[tuple[int, int]]:
    return [(i, node) for node, load in zip(nodes, loads) for i in range(load)]


def top_column_index(loads: tuple[int, ...], block: int) -> int:
    return sum(loads[:block]) + loads[block] - 1


def main() -> None:
    # The exact forward-difference identity J U = K, checked in a small box.
    for h in range(9):
        for i in range(4):
            for k in range(6):
                lhs = sum(
                    ((-1) ** (k - j)) * comb(k, j) * jet_entry(h, i, j)
                    for j in range(k + 1)
                )
                rhs = falling(h, i) * factorial(k) * stirling2(h - i, k)
                assert lhs == rhs

    # The transformed column has exact l1 cost 2^k and central-binomial sup cost.
    for k in range(9):
        coefficients = [((-1) ** (k - j)) * comb(k, j) for j in range(k + 1)]
        assert sum(abs(x) for x in coefficients) == 1 << k
        assert max(abs(x) for x in coefficients) == comb(k, k // 2)

    # Concrete actual-column circuit: odd node plus a 2^3-spaced even cluster.
    nodes = (1, 8, 16, 24)
    loads = (1, 3, 3, 3)
    total_columns = sum(loads)
    rows = total_columns - 1
    columns = profile_columns(nodes, loads)
    matrix = [[jet_entry(h, i, node) for i, node in columns] for h in range(rows)]

    full_formula = confluent_det(nodes, loads)
    top_weights = []
    top_determinants = []
    predicted_losses = []
    for block in range(len(nodes)):
        deleted = top_column_index(loads, block)
        square = [[value for c, value in enumerate(row) if c != deleted] for row in matrix]
        determinant = abs(det_bareiss(square))
        reduced_loads = list(loads)
        reduced_loads[block] -= 1
        expected = abs(confluent_det(nodes, tuple(reduced_loads)))
        assert determinant == expected
        top_determinants.append(determinant)
        top_weights.append(v2(determinant))

        loss = v2(factorial(loads[block] - 1))
        for other in range(len(nodes)):
            if other != block:
                loss += loads[other] * v2(nodes[block] - nodes[other])
        predicted_losses.append(loss)
        assert v2(full_formula) - v2(determinant) == loss

    q = 3
    active_A = max(loads) - 1
    lower_bound = q * (rows - active_A - 1)
    assert predicted_losses[0] == 0
    assert min(predicted_losses[1:]) >= lower_bound
    forced_gap = max(top_weights) - min(top_weights)
    assert forced_gap == max(predicted_losses) - min(predicted_losses)
    assert forced_gap >= lower_bound
    # Taking S=C\{e,f} leaves precisely the two deletion bases, so this
    # valuation difference is an attained forced-basis increment.
    odd_weight = top_weights[0]
    cheapest_bulk_weight = min(top_weights[1:])
    assert odd_weight - cheapest_bulk_weight >= lower_bound

    report = (
        Path(__file__).resolve().parents[1]
        / "T4-ACTUAL-JET-ROY-GAUGE-HEREDITARY-TAU-COUNTEREXAMPLE.md"
    )
    text = report.read_text(encoding="utf-8")
    markers = (
        "ACTUAL_ROY_ORIGINAL_COLUMN_GAUGE:                  ZERO",
        "STIRLING_CHANGE_IS_ROY_METRIC_DIAGONAL:            FALSE",
        "ACTUAL_JET_RESTRICTION_CRITICAL_TAU:               PROVED",
        "ACTIVE_TAU_LOWER_POWER:                            27/20",
        "UNIFORM_SUBCRITICAL_HEREDITARY_TAU:                FALSE",
        "NARROW_ADAPTED_QUOTIENT_CHAIN_TAU:                 OPEN",
        "SCHANUEL_PROVED:                                   FALSE",
    )
    for marker in markers:
        assert marker in text, marker

    print("T4_ACTUAL_JET_ROY_GAUGE_HEREDITARY_TAU_COUNTEREXAMPLE=PASS")
    print(f"nodes={nodes} loads={loads} top_v2={top_weights}")
    print(f"predicted_losses={predicted_losses} tau_lower={forced_gap}")


if __name__ == "__main__":
    main()
