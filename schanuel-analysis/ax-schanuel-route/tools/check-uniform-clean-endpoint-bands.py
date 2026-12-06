#!/usr/bin/env python3
"""Audit the uniform clean-range endpoint-band proof."""

from __future__ import annotations

import importlib.util
from math import comb
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


STAIR = load("check-explicit-total-degree-central-staircase.py", "band_stair")
BASE = STAIR.BASE


def r0_witness(L: int, q: int, n: int):
    """Find the constructive r=0 witness used in Section 3."""
    beta = 4 * L - q
    w = max(-beta, min(beta, n))
    if (q + w) % 2:
        w = w + 1 if w < beta else w - 1
    e = n - w
    assert -L <= e <= L and -beta <= w <= beta and not (q + w) % 2
    u = (q + w) // 2
    v = (q - w) // 2
    assert 0 <= u <= 2 * L and 0 <= v <= 2 * L
    i, j = (e, 0) if e >= 0 else (0, -e)
    return i, j, u, v


def audit_degree(L: int):
    deficit = STAIR.surplus_formula(L)
    if L >= 5:
        assert comb(L + 4, 4) >= (2 * L + 1) ** 2 >= deficit
    elif L in (3, 4):
        assert comb(L + 4, 4) >= deficit

    actual_L2 = None
    if L == 2:
        _B, _Q, size, _surplus = STAIR.ledger(L)
        actual_L2 = set(STAIR.staircase(L, size))

    full_q_range = range(2 * L + 2, 4 * L)
    q_values = (full_q_range if L <= 30 else sorted({
        2 * L + 2, 2 * L + 3, 3 * L, 4 * L - 2, 4 * L - 1
    }))
    for q in q_values:
        left, right = BASE.central_bounds(L, q)
        assert (left, right) == (-q - L + 2, q + L - 2)
        alpha = 5 * L - q
        witnesses = []
        test_labels = (range(-alpha, alpha + 1) if L <= 30 else
                       sorted({-alpha, -alpha + 1, -1, 0, 1,
                               alpha - 1, alpha}))
        for n in test_labels:
            column = r0_witness(L, q, n)
            i, j, u, v = column
            assert min(i, j) + u + v == q
            assert i - j + u - v == n
            assert sum(column) <= 5 * L - 1
            if actual_L2 is not None:
                # The constructive first witness need not survive a tie;
                # exhaust the small base case for an alternative witness.
                if column not in actual_L2:
                    alternatives = [
                        c for c in actual_L2
                        if min(c[0], c[1]) + c[2] + c[3] == q
                        and c[0] - c[1] + c[2] - c[3] == n
                    ]
                    assert alternatives, (L, q, n, column)
                    column = alternatives[0]
            witnesses.append(column)
        if L <= 30:
            assert len(witnesses) == 2 * alpha + 1
        rho = q + L - 2
        assert (2 * rho + 1) - (2 * alpha + 1) == 4 * (q - 2 * L - 1)
    return {"L": L, "clean_pages": 2 * L - 2, "deficit": deficit}


if __name__ == "__main__":
    samples = []
    for degree in range(2, 1001):
        report = audit_degree(degree)
        if degree <= 8 or degree in (100, 1000):
            samples.append(report)
    for report in samples:
        print(report)
    print("PASS: clean endpoint-band intervals are uniform in L")
