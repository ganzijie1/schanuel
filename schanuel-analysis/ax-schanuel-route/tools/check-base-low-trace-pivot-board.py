#!/usr/bin/env python3
"""Check the closed Ferrers formula for base-page low-trace pivots."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "peeling", HERE / "check-peeling-terminal-embedding-modp.py")
assert SPEC is not None and SPEC.loader is not None
PEEL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PEEL)


def expected_board(q, g):
    assert q >= 1 and 0 <= g <= 2
    s = q + 1
    h = 2 * q + 1
    first_saturated = 2 * s + 1 + q * q + 3 * q
    start = first_saturated - 2 * h + g
    board = []
    for radial in range(start, first_saturated):
        stage = (radial - start) // 2 + 1
        board.extend((radial, deficit)
                     for deficit in range(2, 2 * stage + 2))
    if q == 1 and g == 0:
        board.remove((start, 3))
    return board


def audit(q, g, prime):
    s = q + 1
    data = PEEL.relation_data(s, 1, g, prime)
    trace = data["low_map"] * data["kernel"]
    pivots = PEEL.independent_columns(trace.transpose())
    actual = [data["low_row_labels"][i] for i in pivots]
    expected = expected_board(q, g)
    return {
        "q": q,
        "s": s,
        "g": g,
        "rank": trace.rank(),
        "expected_rank": len(expected),
        "board_formula_holds": actual == expected,
        "first_pivots": actual[:8],
        "last_pivots": actual[-8:],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pairs", nargs="*",
                        default=["1:0", "1:1", "1:2",
                                 "2:0", "2:1", "2:2"])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for pair in args.pairs:
        q, g = map(int, pair.split(":"))
        result = audit(q, g, args.prime)
        print(result, flush=True)
        assert result["board_formula_holds"]

