#!/usr/bin/env python3
"""Closed label/Hall audit for the two newborn terminal arm blocks."""

from __future__ import annotations

import argparse


def block(s, k):
    assert s >= 3 and k in (0, 1)
    u = s * s + 3 + k
    source0 = 2 * u - 2 * s - 4
    source1 = source0 + 2
    target0 = s * s + u - 2
    target1 = target0 + 1
    assert source0 < source1 <= target0 < target1
    return {
        "k": k,
        "u": u,
        "source_labels": (source0, source1),
        "target_labels": (target0, target1),
        "ordered_gaps": (target0 - source0, target1 - source1),
        "inner_gap": target0 - source1,
    }


def audit(max_s):
    reports = []
    for s in range(3, max_s + 1):
        blocks = [block(s, k) for k in (0, 1)]
        assert blocks[0]["source_labels"][1] == blocks[1]["source_labels"][0]
        assert blocks[0]["target_labels"][1] == blocks[1]["target_labels"][0]
        reports.append({"s": s, "blocks": blocks})
    return reports


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-s", type=int, default=20)
    args = parser.parse_args()
    for report in audit(args.max_s):
        print(report)

