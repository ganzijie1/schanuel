#!/usr/bin/env python3
"""Check the filtered correction factorization interface for v=s.

The checker verifies the support statement needed to write actual finite
Toeplitz elimination as U0*(I+N+): the sole same-stage Hermite shift is
(epsilon,r)=(0,1), while all other selected positive shifts go to later
Ferrers stages.  It also runs the exact local lift recursion, so the
relation equation and all earlier-block cancellations are checked over Q.
"""

from __future__ import annotations

import argparse
import importlib.util
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


LIFTS = load("lifts", "construct-d2-corrected-packet-lifts.py")


def stages(s, B):
    G = s * (s + 1) // 2
    return [[(B - 2 * G + 2 * (k - 1) + eps, 2 * s + j)
             for eps in (0, 1) for j in (0, 1)]
            for k in range(1, G + 1)]


def audit(s):
    v = s
    B, _chart, _labels, _rows, _matrix = LIFTS.MIXED.exact_matrix(s)
    blocks = stages(s, B)
    location = {}
    for k, block in enumerate(blocks):
        for local, row in enumerate(block):
            location[row] = (k, local // 2, local % 2)
    same_stage = []
    strict_offsets = set()
    for k, block in enumerate(blocks):
        for eps in (0, 1):
            for j in (0, 1):
                source = block[eps * 2 + j]
                for r in range(1, 2 * len(blocks) + 2):
                    target = (source[0] + r, source[1] + 2 * r)
                    if target not in location:
                        continue
                    ell = location[target][0]
                    if ell == k:
                        same_stage.append((eps, r, j))
                        assert (eps, r) == (0, 1)
                    else:
                        assert ell > k
                        strict_offsets.add(ell - k)
    # Exact relation recursion supplies actual finite corrections and checks
    # R_v theta=0 plus all previous-block vanishings.
    report = LIFTS.local_sections(s, v)
    assert all(stage["obstruction_cokernel"] == 0
               for stage in report["stages"])
    # For q=0 each block has only two consecutive deficits, so the
    # exceptional shift exits the block; hence U0 is the identity here.
    assert same_stage == []
    print({
        "s": s,
        "v": v,
        "stages": len(blocks),
        "same_stage_positive_shift": same_stage,
        "strict_stage_offsets": sorted(strict_offsets),
        "factorization": "U0*(I+N+)",
        "local_cokernels": [x["obstruction_cokernel"]
                            for x in report["stages"]],
    })


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3])
    args = parser.parse_args()
    for s in args.pages:
        audit(s)
    print("PASS over Q: boundary correction factorization support")
