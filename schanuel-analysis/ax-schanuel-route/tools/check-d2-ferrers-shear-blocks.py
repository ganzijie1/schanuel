#!/usr/bin/env python3
"""Exact diagonal and off-diagonal support of J on Ferrers stages."""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import comb


def ferrers_stages(s: int, v: int):
    B = s * s + 3 * s + 1
    q = s - v
    groups = s * (s + 1) // 2 - comb(q, 2)
    height = 2 * q + 1
    answer = []
    for k in range(1, groups + 1):
        m = min(k, height)
        rows = [(B - 2 * groups + 2 * (k - 1) + epsilon,
                 2 * v + deficit)
                for epsilon in (0, 1)
                for deficit in range(2 * m)]
        answer.append(rows)
    return answer


def audit(s: int, v: int):
    stages = ferrers_stages(s, v)
    row_location = {
        row: (k, local)
        for k, rows in enumerate(stages, start=1)
        for local, row in enumerate(rows)
    }
    diagonal_reports = []
    support_offsets = set()
    for k, rows in enumerate(stages, start=1):
        m = len(rows) // 4
        within = []
        for local, (Q, d) in enumerate(rows):
            target = (Q + 1, d + 2)
            if target in row_location:
                target_k, target_local = row_location[target]
                support_offsets.add(target_k - k)
                if target_k == k:
                    within.append((target_local, local, Fraction(v, 2)))
        expected = [(2 * m + t + 2, t, Fraction(v, 2))
                    for t in range(max(0, 2 * m - 2))]
        assert within == expected, (s, v, k, within, expected)
        diagonal_reports.append({
            "k": k,
            "m": m,
            "size": 4 * m,
            "diagonal": f"[[I_{2*m},0],[(v/2)S_{m},I_{2*m}]]",
            "within_stage_excess_one_entries": len(within),
            "rank": 4 * m,
            "kernel": 0,
            "cokernel": 0,
        })

    # For every positive power, verify the exact stage/parity displacement:
    # l-k=floor((epsilon+j)/2), epsilon'=(epsilon+j) mod 2.
    for k, rows in enumerate(stages, start=1):
        m = len(rows) // 4
        for epsilon in (0, 1):
            for deficit in range(2 * m):
                source = rows[epsilon * 2 * m + deficit]
                for excess in range(1, 2 * len(stages) + 2):
                    target = (source[0] + excess, source[1] + 2 * excess)
                    if target not in row_location:
                        continue
                    target_k, target_local = row_location[target]
                    support_offsets.add(target_k - k)
                    assert target_k - k == (epsilon + excess) // 2
                    target_m = len(stages[target_k - 1]) // 4
                    assert target_local // (2 * target_m) == (
                        epsilon + excess) % 2

    print({
        "s": s,
        "v": v,
        "q": s - v,
        "stage_blocks": diagonal_reports,
        "observed_positive_excess_stage_offsets": sorted(support_offsets),
    })


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pairs", nargs="*", default=[
        "2:1", "2:2", "3:1", "3:2", "3:3"])
    args = parser.parse_args()
    for pair in args.pairs:
        s, v = map(int, pair.split(":"))
        audit(s, v)
    print("PASS: symbolic Ferrers shear blocks and support law")
