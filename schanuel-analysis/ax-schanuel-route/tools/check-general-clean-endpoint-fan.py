#!/usr/bin/env python3
"""Audit the all-s clean-page finite endpoint fan.

This is a combinatorial/source-legality certificate.  It proves no rank
statement.  Exact endpoint entries are used only to audit support separation.
"""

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


COUPLED = load("check-coupled-newton-shell-elimination.py", "fan_coupled")
STAIR = load("check-explicit-total-degree-central-staircase.py", "fan_stair")
NEWTON = COUPLED.NEWTON


def stable_types(s: int):
    return {
        (a, r, v)
        for a in range(2 * s + 2)
        for r in range(a + 1)
        for v in range(s + 1)
        if a + r + 2 * v <= 2 * s + 1
    }


def actual_types(L: int, s: int):
    return {
        (a, r, v)
        for a in range(2 * L + 1)
        for r in range(min(a, 2 * L - a) + 1)
        for v in range(s + 1)
        if a + r + 2 * v <= 2 * s + 1
    }


def column_from_type(L: int, a: int, r: int, u: int, v: int):
    e = L - a
    if e >= 0:
        return e + r, r, u, v
    return r, r - e, u, v


def high_degree_count_formula(L: int):
    return comb(L + 5, 4) - 2


def high_degree_count_direct(L: int):
    B = 2 * L + 1
    return sum(
        i + j + u + v > 5 * L - 2
        for i in range(L + 1)
        for j in range(L + 1)
        for u in range(B)
        for v in range(B)
    )


def type_and_staircase_audit():
    reports = []
    for s in range(1, 31):
        types = stable_types(s)
        assert len(types) == 2 * comb(s + 3, 3)
        assert max(r + v for _a, r, v in types) == s
        # L=s+1 is exactly the first degree where the opposite triangle cap
        # becomes automatic.
        assert actual_types(s + 1, s) == types
        if s >= 2:
            assert actual_types(s, s) != types

    for L in range(2, 13):
        B, _Q, _G, omitted = STAIR.ledger(L)
        high = high_degree_count_direct(L)
        assert high == high_degree_count_formula(L)
        assert high > B * B >= omitted
        for s in range(1, 2 * L - 1):
            q = B + s
            types = actual_types(L, s)
            maximum_degree = 0
            for a, r, v in types:
                assert r + v <= s
                for u in range(B):
                    column = column_from_type(L, a, r, u, v)
                    i, j, uu, vv = column
                    assert 0 <= i <= L and 0 <= j <= L
                    assert uu == u and vv == v
                    assert r + u + v < q
                    assert L - (i - j) + min(i, j) + 2 * v <= 2 * s + 1
                    degree = sum(column)
                    assert degree <= 3 * L + s <= 5 * L - 2
                    maximum_degree = max(maximum_degree, degree)

            # Construct the prescribed staircase only in modest sizes; the
            # all-L membership proof is the strict upper-count argument.
            if L <= 7:
                chosen = set(STAIR.staircase(L, STAIR.ledger(L)[2]))
                for a, r, v in types:
                    for u in range(B):
                        assert column_from_type(L, a, r, u, v) in chosen
            reports.append((L, s, len(types), maximum_degree))
    return reports


def support_audit():
    reports = []
    for s in range(1, 8):
        # Audit the sharp threshold and the two degrees immediately above it.
        for L in range(2 * s + 1, 2 * s + 4):
            B, q = 2 * L + 1, 2 * L + 1 + s
            stirling = NEWTON.stirling2_table(q)
            negative = [-(q + L - D) for D in range(2, 2 * s + 2)]
            checked = 0
            for a, r, v in stable_types(s):
                for u in range(B):
                    column = column_from_type(L, a, r, u, v)
                    for n in negative:
                        assert NEWTON.scaled_entry(q, n, column, stirling) == 0
                        checked += 1
            reports.append((s, L, checked))

        # At L=2s the single explicit type reaches the reflected endpoint.
        L = 2 * s
        B, q = 2 * L + 1, 2 * L + 1 + s
        column = column_from_type(L, 2 * s - 1, 0, 0, 1)
        assert column == (1, 0, 0, 1)
        n = -3 * L + s
        value = NEWTON.scaled_entry(q, n, column, NEWTON.stirling2_table(q))
        assert value != 0
    return reports


if __name__ == "__main__":
    type_reports = type_and_staircase_audit()
    support_reports = support_audit()
    print({
        "stable_counts": {s: 2 * comb(s + 3, 3) for s in range(1, 8)},
        "source_audits": len(type_reports),
        "support_audits": len(support_reports),
        "sharp_failure_degrees": {s: 2 * s for s in range(1, 8)},
    })
    print("PASS: every fixed clean page has a legal stable finite endpoint fan")
