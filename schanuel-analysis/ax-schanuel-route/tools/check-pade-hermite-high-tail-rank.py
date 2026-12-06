#!/usr/bin/env python3
"""Check the explicit high-tail rank formula of Note 1209."""

from __future__ import annotations

import argparse
from math import comb

from flint import nmod_mat


def overlap(left1, right1, left2, right2):
    return max(0, min(right1, right2) - max(left1, left2) + 1)


def predicted(s, j, n):
    if j == 0:
        return 0
    T = 4 * s + 2
    h_full = overlap(T, T + j - 1, 2 * n, 2 * n + 4 * s - 1)
    h_interior = overlap(T, T + j - 1, 2 * n, 2 * n + 2 * s + 1)
    return min(4 * s - 2, h_full) - min(2 * s - 2, h_interior)


def polynomial(a, r, D, shift, A, prime):
    answer = [0] * (A + 1)
    for i in range(r + 1):
        for k in range(D - a + 1):
            degree = shift + a + r + i + k
            if degree <= A:
                answer[degree] = (
                    answer[degree]
                    + comb(r, i) * 2 ** (r - i) * comb(D - a, k)
                ) % prime
    return answer


def matrix(columns, rows, prime):
    out = nmod_mat(len(rows), len(columns), prime)
    for j, column in enumerate(columns):
        for i, degree in enumerate(rows):
            out[i, j] = column[degree]
    return out


def hstack(left, right, prime):
    out = nmod_mat(left.nrows(), left.ncols() + right.ncols(), prime)
    for i in range(out.nrows()):
        for j in range(left.ncols()):
            out[i, j] = left[i, j]
        for j in range(right.ncols()):
            out[i, left.ncols() + j] = right[i, j]
    return out


def audit(s, max_j, max_n, prime):
    D = 2 * s + 1
    natural = 2 * s - 1
    full_types = [(a, 0) for a in range(natural + 1)]
    for r in range(1, s):
        full_types.extend([(natural - r, r), (natural - r - 1, r)])
    interior_types = [(a, 0) for a in range(2 * s - 2)]
    checked = 0
    for j in range(max_j + 1):
        A = 4 * s + 1 + j
        rows = list(range(4 * s + 2, A + 1))
        for n in range(1, max_n + 1):
            full = matrix([
                polynomial(a, r, D, 2 * n, A, prime)
                for a, r in full_types
            ], rows, prime)
            interior = matrix([
                polynomial(a, r, D, 2 * n, A, prime)
                for a, r in interior_types
            ], rows, prime)
            actual = full.rank() - interior.rank()
            expected = predicted(s, j, n)
            assert actual == expected, (s, j, n, actual, expected)
            checked += 1
    return {"s": s, "pairs_checked": checked}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4])
    parser.add_argument("--max-j", type=int, default=18)
    parser.add_argument("--max-n", type=int, default=18)
    parser.add_argument("--prime", type=int, default=1009)
    args = parser.parse_args()
    for value in args.s:
        print(audit(value, args.max_j, args.max_n, args.prime), flush=True)
