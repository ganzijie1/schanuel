#!/usr/bin/env python3
"""Check row capacities for the normalized lambda-slice bottom flags."""

from __future__ import annotations

import argparse
import importlib.util
from collections import defaultdict
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "slice_flag", HERE / "check-missing-lambda-slice-monomial-flag.py")
assert SPEC is not None and SPEC.loader is not None
SLICE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SLICE)


def audit(s):
    D = 2 * s + 1
    L0 = D - 1
    B = s * s + 3 * s + 1
    K = s * (s + 1)
    width = 2 * s - 2
    T = 4 * s + 2
    maximum_degree = 2 * s * (s + 2) + 1
    L = (2 * s * s - s + 3) // 2
    U = L - 1
    Y = [2, 3, 1]

    normalized = defaultdict(list)
    for lam, labels in SLICE.slices(s, U).items():
        polynomials = []
        for p, kind in labels:
            poly = SLICE.power(Y, p)
            if kind == "odd":
                poly = SLICE.shifted(poly, 1)
            elif kind == "right":
                poly = SLICE.multiply([1, 1], poly)
            polynomials.append(poly)
        minimum_degree = min(
            next(i for i, value in enumerate(poly) if value)
            for poly in polynomials)
        for r in range(len(labels)):
            H = 2 * lam - 2 + minimum_degree + r
            normalized[H].append((lam, r))

    reserved = {(D + u, 2 * D + b)
                for u in range(K) for b in range(width)}
    minimum_slack = None
    reports = []
    for H, columns in sorted(normalized.items()):
        assert len({lam for lam, _r in columns}) == len(columns)
        minimum_lambda = min(lam for lam, _r in columns)
        candidates = []
        for q in range(B):
            degree = 2 * q - L0 - H
            level = q - L0 - H + minimum_lambda
            if (T <= degree <= maximum_degree and level >= 1
                    and (q, degree) not in reserved):
                candidates.append(q)
        slack = len(candidates) - len(columns)
        reports.append((H, len(columns), len(candidates), slack))
        minimum_slack = slack if minimum_slack is None else min(minimum_slack,
                                                                slack)
    deficits = [item for item in reports if item[3] < 0]
    return {"s": s, "columns": sum(len(x) for x in normalized.values()),
            "bottom_labels": len(normalized),
            "minimum_capacity_slack": minimum_slack,
            "deficits": deficits,
            "total_deficit": sum(-item[3] for item in deficits),
            "all_bottom_hankel_blocks_fit": not deficits}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4, 5])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
