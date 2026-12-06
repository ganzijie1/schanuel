#!/usr/bin/env python3
"""Audit the endpoint defect and the no-invisible-column obstruction.

The checker deliberately does not compute a full rank.  It verifies the
closed leading-label inequalities and exhibits the exact rows on which the
tempting local endpoint vectors fail.
"""

from __future__ import annotations

import importlib.util
from math import comb, factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COUPLED = load("check-coupled-newton-shell-elimination.py", "endpoint_coupled")
NEWTON = COUPLED.NEWTON


def valuation(column):
    i, j, u, v = column
    return min(i, j) + u + v


def leading_label(column):
    i, j, u, v = column
    return i - j + u - v


def evaluate(q, n, vector, stirling):
    return sum(
        coefficient * NEWTON.scaled_entry(q, n, column, stirling)
        for column, coefficient in vector.items()
    )


def audit(L: int):
    assert L >= 2
    Q, labels, columns = COUPLED.data(L)
    qstar = 2 * L + 2
    assert qstar < Q
    stirling = NEWTON.stirling2_table(qstar)

    # Every old active column is already seen at its leading row.  In
    # particular, no individual column can be an old-boundary state.
    active = [column for column in columns if valuation(column) < qstar]
    for column in active:
        q0, n0 = valuation(column), leading_label(column)
        left, right = NEWTON.STAIR.BASE.central_bounds(L, q0)
        assert left <= n0 <= right
        i, j, _u, _v = column
        assert NEWTON.scaled_entry(q0, n0, column, stirling) == (
            factorial(q0) * 2 ** min(i, j)
        )

    # At the first defective page the diagonal shell is exactly the middle
    # interval; four endpoint rows remain for the genuine old boundary.
    shell_labels = {
        leading_label(column) for column in columns
        if valuation(column) == qstar
    }
    assert shell_labels == set(range(-3 * L + 2, 3 * L - 1))
    left, right = NEWTON.STAIR.BASE.central_bounds(L, qstar)
    assert (left, right) == (-3 * L, 3 * L)
    missing = sorted(set(range(left, right + 1)) - shell_labels)
    assert missing == [-3 * L, -3 * L + 1, 3 * L - 1, 3 * L]

    # Regression witness for the tempting but false three-column anchor.
    E = {(L, 0, 2 * L, 0): 1}
    B = (L, 0, 2 * L - 1, 0)
    A = (L - 1, 0, 2 * L, 0)
    C = (L, 0, 2 * L, 1)
    H = {B: 1, A: -L, C: comb(L, 2)}
    e_failure = evaluate(2 * L, 3 * L, E, stirling)
    h_failure = evaluate(2 * L - 1, 3 * L - 1, H, stirling)
    assert e_failure == factorial(2 * L)
    assert h_failure == factorial(2 * L - 1)

    # The upper pre-jump edge sees exactly one source family.  Its matrix is
    # the lower-triangular Stirling transform u! S(q,u).
    edge_columns = [(L, 0, u, 0) for u in range(2 * L + 1)]
    edge_set = set(edge_columns)
    for q in range(2 * L + 1):
        for u, column in enumerate(edge_columns):
            value = NEWTON.scaled_entry(q, L + q, column, stirling)
            assert value == factorial(u) * stirling[q][u]
        for column in active:
            if column not in edge_set:
                assert NEWTON.scaled_entry(q, L + q, column, stirling) == 0
    assert all(
        NEWTON.scaled_entry(q, L + q, edge_columns[q], stirling)
        == factorial(q)
        for q in range(2 * L + 1)
    )

    return {
        "L": L,
        "page": qstar,
        "active_columns_seen_at_leading_row": len(active),
        "missing_endpoints": missing,
        "false_outer_anchor_first_value": e_failure,
        "false_inner_anchor_first_value": h_failure,
        "upper_edge_stirling_size": 2 * L + 1,
    }


if __name__ == "__main__":
    for degree in range(2, 9):
        print(audit(degree))
    print("PASS: first endpoint defect has no invisible single-column anchor")
