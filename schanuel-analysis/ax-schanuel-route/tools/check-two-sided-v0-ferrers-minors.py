#!/usr/bin/env python3
"""Verify the explicit two-sided v=0 Ferrers pivot minors."""

from __future__ import annotations

import argparse
from math import comb

import sympy as sp


def coefficient(D, a, r, degree):
    answer = 0
    for i in range(r + 1):
        j = degree - a - r - i
        if 0 <= j <= D - a:
            answer += comb(r, i) * 2 ** (r - i) * comb(D - a, j)
    return answer


def audit(s):
    D = 2 * s + 1
    reports = []
    for height in range(1, 2 * s + 1):
        pairs = height // 2
        columns = []
        for r in range(1, pairs + 1):
            columns.extend([(D - r, r), (D - r - 1, r)])
        if height % 2:
            r = pairs + 1
            columns.append((D - r, r))
        rows = list(range(D + 1, D + height + 1))
        matrix = sp.Matrix([
            [coefficient(D, a, r, degree) for a, r in columns]
            for degree in rows
        ])
        expected = ((-1) ** pairs
                    if height % 2 == 0
                    else (-1) ** pairs * 3 * (pairs + 1))
        assert matrix.det() == expected
        reports.append(expected)
    return {"s": s, "prefix_determinants": reports}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=list(range(1, 9)))
    args = parser.parse_args()
    for value in args.s:
        print(audit(value))
