#!/usr/bin/env python3
"""Audit Schwarz exponents, factorial content, and Philippon scale ratios."""

from __future__ import annotations

import math


def jet_count(n: int, T: int) -> int:
    return math.comb(T + n - 1, n)


def jet_weight(n: int, T: int) -> int:
    return n * math.comb(T + n - 1, n + 1)


def factorial_log_content(n: int, T: int) -> float:
    # sum_{|alpha|<T} log(alpha!), alpha! = product_i alpha_i!
    return n * sum(
        math.comb(T - m + n - 2, n - 1) * math.lgamma(m + 1)
        for m in range(T)
    )


def enumerate_weight(n: int, T: int) -> tuple[int, int]:
    count = 0
    weight = 0

    def visit(position: int, remaining: int, total: int):
        nonlocal count, weight
        if position == n:
            count += 1
            weight += total
            return
        for value in range(remaining + 1):
            visit(position + 1, remaining - value, total + value)

    # This visits |alpha| <= T-1 exactly once.
    visit(0, T - 1, 0)
    return count, weight


def largest_superlinear_order(n: int, D: int) -> int:
    columns = math.comb(D + n + 1, n + 1)
    T = 1
    while jet_count(n, T + 1) < columns:
        T += 1
    return T


def optimized_ledger(n: int, D: int, defect: int = 1):
    T = largest_superlinear_order(n, D)
    L = jet_count(n, T)
    W = jet_weight(n, T)
    factorial = factorial_log_content(n, T)

    # Entire exponential-type model log |f_j|_R <= D R, with zero base height.
    radius = W / (L * D)
    assert radius > 1
    schwarz = W * math.log(radius) - L * D * radius - 0.5 * L * math.log(L)
    schwarz = max(schwarz, 0.0)

    determinant_degree = L * D
    certified_cost = (factorial + L * D) * determinant_degree**defect
    determinant_ratio = schwarz / certified_cost

    # Hypothetical perfect aggregation back to degree D, first without and
    # then with the factorial content spread evenly among the L outputs.
    per_column_smallness = schwarz / L
    perfect_no_factorial_ratio = per_column_smallness / D ** (defect + 1)
    perfect_with_factorial_ratio = per_column_smallness / (
        (factorial / L + D) * D**defect
    )

    return {
        "n": n,
        "D": D,
        "T": T,
        "L": L,
        "W": W,
        "radius": radius,
        "factorial_over_W_logT": factorial / (W * math.log(T)),
        "determinant_philippon_ratio": determinant_ratio,
        "perfect_aggregation_no_factorial_ratio": perfect_no_factorial_ratio,
        "perfect_aggregation_with_factorial_ratio": perfect_with_factorial_ratio,
    }


def audit():
    exact = []
    for n in range(1, 5):
        for T in range(2, 8):
            count, weight = enumerate_weight(n, T)
            assert count == jet_count(n, T)
            assert weight == jet_weight(n, T)
            assert weight * (n + 1) == n * (T - 1) * count
        exact.append((n, jet_count(n, 7), jet_weight(n, 7)))

    ledgers = [optimized_ledger(n, D) for n in (1, 2, 3) for D in (20, 40, 80)]

    # With natural factorial clearing the certified ratios are already far
    # below one.  Zero means that the elementary Hadamard bound is not yet
    # positive at that finite scale, which only strengthens the audit.
    assert all(row["determinant_philippon_ratio"] < 1e-3 for row in ledgers)
    assert all(row["perfect_aggregation_with_factorial_ratio"] < 2e-2 for row in ledgers)

    # If factorial height is illegally ignored, only the edge n=k=1 improves;
    # n>=2 eventually loses the required D^(k+1) scale.
    edge = [row for row in ledgers if row["n"] == 1]
    assert edge[-1]["perfect_aggregation_no_factorial_ratio"] > edge[0]["perfect_aggregation_no_factorial_ratio"]

    return {"exact_combinatorics": exact, "optimized_ledgers": ledgers}


if __name__ == "__main__":
    result = audit()
    print(result)
    print("PASS: Schwarz gain is spent by determinant size and factorial height")
