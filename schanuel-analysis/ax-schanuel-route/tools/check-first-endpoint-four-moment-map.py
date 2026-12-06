#!/usr/bin/env python3
"""Verify the exact endpoint compression into Stirling moments.

The proof audit is columnwise.  On the coordinate subspace where the outer
Z-edge is zero, every old column either belongs to one of the displayed
families with the stated weight or has zero endpoint entry.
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


COUPLED = load("check-coupled-newton-shell-elimination.py", "moment_coupled")
NEWTON = COUPLED.NEWTON


def moment_weight(k: int, u: int, stirling) -> int:
    return factorial(u) * stirling[k][u]


def predicted_top(L: int, column, stirling) -> int:
    i, j, u, v = column
    q = 2 * L + 2
    if (i, j, v) == (L, 0, 1):
        return q * moment_weight(q - 1, u, stirling)
    if (i, j, v) == (L - 1, 0, 0):
        return q * (L - 1) * moment_weight(q - 1, u, stirling)
    if (i, j, v) == (L - 2, 0, 0):
        return moment_weight(q, u, stirling)
    if (i, j, v) == (L, 1, 0):
        return 2 * q * moment_weight(q - 1, u, stirling)
    return 0


def predicted_next(L: int, column, stirling) -> int:
    i, j, u, v = column
    q = 2 * L + 2
    if (i, j, v) == (L, 0, 1):
        return q * (q - 1) * L * moment_weight(q - 2, u, stirling)
    if (i, j, v) == (L - 1, 0, 1):
        return q * moment_weight(q - 1, u, stirling)
    if (i, j, v) == (L - 1, 0, 0):
        return (q * (q - 1) * comb(L - 1, 2)
                * moment_weight(q - 2, u, stirling))
    if (i, j, v) == (L - 2, 0, 0):
        return q * (L - 2) * moment_weight(q - 1, u, stirling)
    if (i, j, v) == (L - 3, 0, 0):
        return moment_weight(q, u, stirling)
    if (i, j, v) == (L, 1, 0):
        return (q * (q - 1) * (2 * L - 1)
                * moment_weight(q - 2, u, stirling))
    if (i, j, v) == (L - 1, 1, 0):
        return 2 * q * moment_weight(q - 1, u, stirling)
    return 0


def audit(L: int):
    _Q, _labels, columns = COUPLED.data(L)
    q = 2 * L + 2
    stirling = NEWTON.stirling2_table(q)
    old = [column for column in columns if COUPLED.valuation(column) < q]
    outer = {(L, 0, u, 0) for u in range(2 * L + 1)}

    checked = 0
    for column in old:
        if column in outer:
            continue
        actual = NEWTON.scaled_entry(q, 3 * L, column, stirling)
        assert actual == predicted_top(L, column, stirling), (L, column, actual)
        if L >= 3:
            actual = NEWTON.scaled_entry(q, 3 * L - 1, column, stirling)
            assert actual == predicted_next(L, column, stirling), (
                L, column, actual, predicted_next(L, column, stirling)
            )
        checked += 1

    return {"L": L, "old_nonouter_columns": checked,
            "top_families": 4, "next_families": 7 if L >= 3 else None}


if __name__ == "__main__":
    for degree in range(2, 13):
        print(audit(degree))
    print("PASS: first positive endpoints are exact four/seven-moment maps")
