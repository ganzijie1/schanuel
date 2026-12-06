#!/usr/bin/env python3
"""Regression check for the exact codimension-two block of Note 1133."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "active_block_boundary", HERE / "check-general-stable-boundary-symbol.py")
assert SPEC is not None and SPEC.loader is not None
BOUNDARY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BOUNDARY)


def audit(s: int, prime: int):
    Dmax = 2 * s + 1
    honest = tuple(
        (a, r, v)
        for a in range(Dmax + 1)
        for r in range(a + 1)
        for v in range((Dmax - a - r) // 2 + 1)
    )
    chart = BOUNDARY.saturated_chart(s, honest)
    anchors = [kind for kind in chart if kind[0] + kind[1] + 2 * kind[2] < 2]
    assert set(anchors) == {(0, 0, 0), (1, 0, 0)}
    active = [kind for kind in chart if kind not in anchors]
    assert len(active) == 2 * (s + 1) ** 2 - 2
    for kind in active:
        assert BOUNDARY.coefficient(kind, 0, 0, prime) == 0
        assert all(BOUNDARY.coefficient(kind, 1, k, prime) == 0
                   for k in range(Dmax + 1))
    c0, c1 = (0, 0, 0), (1, 0, 0)
    assert BOUNDARY.coefficient(c0, 0, 0, prime) == 1
    assert all(BOUNDARY.coefficient(c0, 1, k, prime) == 0
               for k in range(Dmax + 1))
    assert BOUNDARY.coefficient(c1, 1, 0, prime) == 1
    for d in range(2, Dmax + 1):
        for k in range(Dmax + 1):
            expected = (-1) ** (d - 1) if k == d - 1 else 0
            assert BOUNDARY.coefficient(c1, d, k, prime) == expected % prime
    return {
        "s": s,
        "chart_size": len(chart),
        "anchors": anchors,
        "active_size": len(active),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=range(1, 9))
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for page in args.pages:
        print(audit(page, args.prime), flush=True)
    print("PASS: the positive-deficit symbol has one exact codimension-two block")
