#!/usr/bin/env python3
"""Audit the complete cross-v first-symbol collision classification."""

from __future__ import annotations

import argparse
from collections import defaultdict


def chart_block(s: int, v: int):
    n = 2*(s-v)+1
    q = (n-1)//2
    diagonal = [(a, 0, v, "diagonal") for a in range(n+1)]
    upper = [(n-r, r, v, "upper") for r in range(1, q+1)]
    lower = [(n-r-1, r, v, "lower") for r in range(1, q+1)]
    return diagonal + upper + lower


def symbol(cell):
    a, r, v, _ = cell
    return r+v, a+r+2*v


def audit(s: int):
    groups = defaultdict(list)
    for v in range(s+1):
        for cell in chart_block(s, v):
            groups[symbol(cell)].append(cell)

    collisions = {key: value for key, value in groups.items()
                  if len({cell[2] for cell in value}) > 1}
    expected_keys = ({(q, 2*s+1) for q in range(1, s+1)} |
                     {(q, 2*s) for q in range(1, s+1)})
    assert set(collisions) == expected_keys

    for (q, d), cells in collisions.items():
        assert len(cells) == q+1
        assert {cell[2] for cell in cells} == set(range(q+1))
        branch = "upper" if d == 2*s+1 else "lower"
        for a, r, v, kind in cells:
            assert r+v == q
            if r == 0:
                n = 2*(s-v)+1
                assert kind == "diagonal"
                assert a == n if branch == "upper" else a == n-1
            else:
                assert kind == branch
    return {"s": s, "collision_rows": len(collisions),
            "largest_chain": s+1}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-s", type=int, default=12)
    args = parser.parse_args()
    for s in range(1, args.max_s+1):
        print(audit(s))
    print("PASS: the two top-deficit chains are all cross-v collisions")
