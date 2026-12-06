#!/usr/bin/env python3
"""Small sector audit for the closed v=0 terminal Ferrers profile."""

from __future__ import annotations

import argparse
from math import comb


PRIME = 1_000_003


def chart(s):
    d = 2 * s + 1
    answer = [(a, 0) for a in range(2, d + 1)]
    for r in range(1, s + 1):
        answer.extend(((d - r, r), (d - r - 1, r)))
    return answer


def coefficient(dmax, a, r, degree):
    # [z^degree] z^(a+r)(2+z)^r(1+z)^(D-a)
    remaining = degree - a - r
    answer = 0
    for first in range(r + 1):
        second = remaining - first
        if 0 <= second <= dmax - a:
            answer += (comb(r, first) * 2 ** (r - first)
                       * comb(dmax - a, second))
    return answer % PRIME


def rank(matrix):
    if not matrix:
        return 0
    a = [row[:] for row in matrix]
    rows, columns = len(a), len(a[0])
    result = 0
    for column in range(columns):
        pivot = next((i for i in range(result, rows)
                      if a[i][column]), None)
        if pivot is None:
            continue
        a[result], a[pivot] = a[pivot], a[result]
        inverse = pow(a[result][column], -1, PRIME)
        a[result] = [value * inverse % PRIME for value in a[result]]
        for i in range(rows):
            if i == result or not a[i][column]:
                continue
            multiplier = a[i][column]
            a[i] = [(a[i][j] - multiplier * a[result][j]) % PRIME
                    for j in range(columns)]
        result += 1
        if result == rows:
            break
    return result


def predicted_increment(s, width):
    if width <= 2:
        return 2 * s
    if width % 3 == 0 and 6 <= width <= 3 * s - 3:
        return 2
    return 1


def sector_profile(s):
    dmax = 2 * s + 1
    types = chart(s)
    profile = []
    for width in range(1, 3 * s + 1):
        total = 0
        for upper in range(2, 4 * s + 1):
            lower = upper - width + 1
            columns = [(a, r) for a, r in types if lower <= a <= upper]
            low_rows = list(range(max(2, lower), upper - 1))
            terminal_rows = [degree for degree in (upper - 1, upper)
                             if 2 <= degree <= 4 * s - 1]
            low = [[coefficient(dmax, a, r, degree) for a, r in columns]
                   for degree in low_rows]
            extended = low + [
                [coefficient(dmax, a, r, degree) for a, r in columns]
                for degree in terminal_rows]
            total += rank(extended) - rank(low)
        profile.append(total)
    return profile


def audit(s):
    profile = sector_profile(s)
    increments = ([profile[0]]
                  + [profile[i] - profile[i - 1]
                     for i in range(1, len(profile))])
    expected = [predicted_increment(s, width)
                for width in range(1, 3 * s + 1)]
    assert increments == expected
    assert profile[-1] == 8 * s - 4
    return {"s": s, "increments": increments,
            "terminal_rank": profile[-1], "tail_width": 3 * s}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=list(range(2, 11)))
    args = parser.parse_args()
    for value in args.s:
        print(audit(value), flush=True)

