#!/usr/bin/env python3
"""Exact checks for Note 2148's relation-wall theorem."""

from __future__ import annotations

import itertools
import math


def monomials(n, cutoff):
    answer = []

    def visit(prefix, remaining):
        if len(prefix) == n - 1:
            answer.append(tuple(prefix + [remaining]))
            return
        for value in range(remaining + 1):
            visit(prefix + [value], remaining - value)

    for degree in range(cutoff + 1):
        visit([], degree)
    return answer


for n in range(1, 6):
    for r in range(8):
        ambient = monomials(n, r + 8)
        R = math.comb(n + r, n)
        assert len(monomials(n, r)) == R
        for d in range(1, 5):
            wall = (r + 1) * d
            standard = [alpha for alpha in ambient if alpha[0] < wall]
            ambient_degrees = [sum(alpha) for alpha in ambient]
            standard_degrees = [sum(alpha) for alpha in standard]
            for M in range(1, R + 1):
                assert sum(ambient_degrees[:M]) == sum(standard_degrees[:M])

print("PASS: Note 2148 complete jet dimension lies below the relation wall")

