#!/usr/bin/env python3
"""Verify the exact two-parity bivariate form of every node-matrix entry."""

from __future__ import annotations

import argparse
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


STAIR = load("check-explicit-total-degree-central-staircase.py", "parity_stair")


def parity_entry(q: int, n: int, column) -> int:
    """Return q! times (2.4), expanding the Laurent multiplicity directly."""
    i, j, u, v = column
    e = i - j
    epsilon = (q + n) & 1
    p = (q + n - epsilon) // 2
    t = (q - n - epsilon) // 2
    value = 0
    for k in range(i + j + 1):
        if (k + e - epsilon) & 1:
            continue
        x_power = (k + e - epsilon) // 2
        y_power = (k - e - epsilon) // 2
        du, dv = p - x_power, t - y_power
        if du < 0 or dv < 0:
            continue
        value += (factorial(q) * comb(i + j, k) * u ** du * v ** dv
                  // (factorial(du) * factorial(dv)))
    return value


def ceil_half(value: int) -> int:
    return -((-value) // 2)


def in_bivariate_ferrers_region(L: int, q: int, n: int) -> bool:
    epsilon = (q + n) & 1
    p = (q + n - epsilon) // 2
    t = (q - n - epsilon) // 2
    c = (3 * (q // (2 * L + 1)) + 1) // 2
    wall = ceil_half(c - L - epsilon)
    return 0 <= p + t + epsilon < STAIR.BASE.terminal_order(L) \
        and p >= wall and t >= wall


def audit(L: int):
    _B, _Q, size, _surplus = STAIR.ledger(L)
    _basis, labels, _unused = STAIR.BASE.central_matrix(L, 1_000_003)
    columns = STAIR.staircase(L, size)
    original = STAIR.exact_scaled_node_matrix(labels, columns)
    selected = set(labels)
    for q in range(STAIR.BASE.terminal_order(L)):
        left, right = STAIR.BASE.central_bounds(L, q)
        for n in range(left - 2, right + 3):
            assert (((q, n) in selected)
                    == in_bivariate_ferrers_region(L, q, n))
    for row, (q, n) in enumerate(labels):
        for col, column in enumerate(columns):
            assert parity_entry(q, n, column) == int(original[row, col]), (
                L, (q, n), column, parity_entry(q, n, column),
                int(original[row, col]))
    return {"L": L, "rows": len(labels), "columns": len(columns),
            "entries_checked": len(labels) * len(columns)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2])
    args = parser.parse_args()
    for degree in args.degrees:
        print(audit(degree), flush=True)
    print("PASS: bivariate parity coefficients equal the original node matrix")
