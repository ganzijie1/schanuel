#!/usr/bin/env python3
"""Verify the single stretched-Ferrers indexing of rows and columns."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ladder", HERE / "check-primitive-wedge-unit-pivot-ladder.py")
assert SPEC is not None and SPEC.loader is not None
LADDER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(LADDER)


def omega(m):
    return {(u, d) for u in range(2 * m + 2) for d in range(2 * m + 2)
            if u // 2 + d // 2 <= m}


def row_pair(key):
    epsilon, eta, rho, y = key
    return 2 * rho + epsilon, 2 * y + eta


def column_pair(key):
    delta, beta, P, X = key
    return 2 * P + delta, 2 * X + beta


def stable_fold(m, column):
    delta, beta, P, X = column
    ell = m - P
    v, h = column_pair(column)
    folded = ell - X if beta == 0 else ell + X + 1
    return v, h, folded


def audit(s):
    _matrix, rows, columns = LADDER.primitive_data(s)
    m = s - 3
    shape = omega(m)
    row_image = [row_pair(key) for key in rows]
    column_image = [column_pair(key) for key in columns]
    assert len(row_image) == len(set(row_image)) == len(shape)
    assert len(column_image) == len(set(column_image)) == len(shape)
    assert set(row_image) == set(column_image) == shape

    # Raw retained rows become (r,t)=(u+d,u), and L has one formula.
    for key in rows:
        epsilon, eta, rho, y = key
        u, d = row_pair(key)
        t = 2 * rho + epsilon
        r = t + eta + 2 * y
        assert (r, t) == (u + d, u)
        old_L = min(2 * s + 1 + rho, 3 * s - 2 - eta - 2 * y)
        new_L = min(2 * s + 1 + u // 2, 3 * s - 2 - d)
        assert old_L == new_L

    folds = 0
    for column in columns:
        _delta, _beta, P, _X = column
        if P < 2:
            continue
        expected_row, _sign = LADDER.expected_pivot(m, column)
        v, _h, folded = stable_fold(m, column)
        assert row_pair(expected_row) == (v, folded)
        folds += 1
    return {"s": s, "omega_points": len(shape),
            "stable_fold_matches": folds}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[3, 4, 5, 6, 7])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
