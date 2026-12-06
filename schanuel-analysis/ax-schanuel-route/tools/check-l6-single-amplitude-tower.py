#!/usr/bin/env python3
"""Expensive modular audit of the L=6 single-top-face Newton tower.

This is separated from the default regression suite: it constructs an
8167-square dense modular matrix.  A full rank result is a characteristic
zero nonvanishing certificate for the displayed fixed column set.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


TOWER = load("check-multilevel-amplitude-tower.py", "l6_single_tower")


def audit(prime: int = 1_000_003):
    L = 6
    B, Q, rows, surplus = TOWER.STAIR.ledger(L)
    assert (B, Q, rows, surplus) == (13, 89, 8167, 114)
    _basis, labels, _unused = TOWER.STAIR.BASE.central_matrix(L, prime)
    non_top = [
        (i, j, a, b)
        for i in range(L + 1)
        for j in range(L + 1)
        if (i, j) != (L, L)
        for a in range(B)
        for b in range(B)
    ]
    quota = B * B - surplus
    top_prefix = [(L, L, a, b) for a in range(B) for b in range(B)][:quota]
    columns = non_top + top_prefix
    assert (len(non_top), quota, len(columns)) == (8112, 55, rows)
    matrix = TOWER.newton_matrix(labels, columns, prime)
    rank = matrix.rank()
    return {
        "L": L,
        "prime": prime,
        "shape": (matrix.nrows(), matrix.ncols()),
        "non_top_columns": len(non_top),
        "top_prefix_columns": quota,
        "rank": rank,
        "defect": rows - rank,
    }


if __name__ == "__main__":
    result = audit()
    print(result, flush=True)
    assert result["rank"] == result["shape"][0]
    print("PASS: L=6 single-top-face Newton tower is nonsingular")

