#!/usr/bin/env python3
"""Audit rational-sector control of the sparse obstruction Ferrers board."""

from __future__ import annotations

import argparse
from collections import defaultdict
from math import comb

from flint import nmod_mat


def coefficient(D, a, r, degree, prime):
    """Coefficient of z^degree in z^(a+r)(2+z)^r(1+z)^(D-a)."""
    k = degree - a - r
    if k < 0:
        return 0
    answer = 0
    for i in range(max(0, k - (D - a)), min(r, k) + 1):
        answer += comb(r, i) * pow(2, r - i, prime) * comb(D - a, k - i)
    return answer % prime


def sectors(s, v):
    B = s * s + 3 * s + 1
    q = s - v
    height = 2 * q + 1
    groups = (s * (s + 1) - q * (q - 1)) // 2
    first_q = B - 2 * groups
    answer = defaultdict(set)
    for k in range(1, groups + 1):
        for epsilon in (0, 1):
            radial = first_q + 2 * (k - 1) + epsilon
            for delta in range(2 * min(k, height)):
                deficit = 2 * v + delta
                answer[deficit - radial].add(deficit)
    return answer


def chart(s):
    D = 2 * s + 1
    answer = [(a, 0) for a in range(2, D + 1)]
    for r in range(1, s + 1):
        answer.extend(((D - r, r), (D - r - 1, r)))
    return answer


def audit(s, prime):
    B = s * s + 3 * s + 1
    D = 2 * s + 1
    kinds = chart(s)
    reports = []
    for v in range(1, s + 1):
        minimum_margin = None
        for gamma, row_set in sectors(s, v).items():
            rows = sorted(row_set)
            columns = [(a, r) for a, r in kinds if 0 <= a - gamma < B]
            matrix = nmod_mat(len(rows), len(columns), prime)
            for i, degree in enumerate(rows):
                for j, (a, r) in enumerate(columns):
                    matrix[i, j] = coefficient(D, a, r, degree, prime)
            rank = matrix.rank()
            assert len(rows) <= len(columns)
            assert rank == len(rows), (s, v, gamma, rows, len(columns), rank)
            margin = len(columns) - len(rows)
            minimum_margin = margin if minimum_margin is None else min(minimum_margin, margin)
        reports.append({"v": v, "sectors": len(sectors(s, v)),
                        "minimum_column_margin": minimum_margin})
    return {"s": s, "prime": prime, "all_sparse_sectors_surjective": True,
            "reports": reports}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=list(range(1, 11)))
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for page in args.pages:
        print(audit(page, args.prime), flush=True)
