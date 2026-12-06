#!/usr/bin/env python3
"""Euler ledger for the filtered amplitude-circuit homology."""

from __future__ import annotations

import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "stair", HERE / "check-explicit-total-degree-central-staircase.py")
assert SPEC is not None and SPEC.loader is not None
STAIR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(STAIR)


def k_formula(L: int) -> int:
    m, r = divmod(L, 4)
    return (
        53 * m * m + 14 * m + 1 if r == 0 else
        5 * m * m if r == 1 else
        21 * m * m + 26 * m + 8 if r == 2 else
        37 * m * m + 62 * m + 26
    )


def ledger(L: int, d: int | None = None):
    B, _Q, rows, delta = STAIR.ledger(L)
    source = (L + 1) ** 2 * B * B
    non_top = source - B * B
    K = B * B - delta
    assert K == k_formula(L)
    assert rows == non_top + K
    result = {"L": L, "Delta": delta, "K": K,
              "non_top_columns": non_top, "rows": rows}
    if d is not None:
        result.update({"H1=first_carry": d, "H0=cokernel": K + d,
                       "Euler=H0-H1": K})
        assert (K + d) - d == K
    return result


if __name__ == "__main__":
    known_d = [2, 1, 0, 0, 3, 0]
    for L, d in enumerate(known_d, start=1):
        print(ledger(L, d))
    for L in range(7, 257):
        ledger(L)
    assert ledger(5, 3)["H0=cokernel"] == 8
    assert ledger(6, 0)["H0=cokernel"] == 55
    print("PASS: exact Euler ledger; filtered circuit boundary rank remains open")
