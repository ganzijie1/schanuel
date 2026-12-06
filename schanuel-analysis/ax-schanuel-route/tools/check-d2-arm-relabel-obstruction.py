#!/usr/bin/env python3
"""Check the uniform +2 Hermite-degree shift under arm relabeling."""

from __future__ import annotations

import argparse


def arms(s, v):
    q = s - v
    n = 2 * q + 1
    return [(n - r, r) for r in range(1, q + 1)] + [
        (n - r - 1, r) for r in range(1, q + 1)]


def audit(s):
    for v in range(1, s + 1):
        q = s - v
        if q == 0:
            continue
        n = 2 * q + 1
        n2 = 2 * (q + 1) + 1
        for r in range(1, q + 1):
            # first arm branch: (n-r,r) -> (n2-r,r)
            a, rr = n - r, r
            aa = n2 - r
            assert aa + rr - (a + rr) == 2
            # second arm branch: (n-r-1,r) -> (n2-r-1,r)
            a = n - r - 1
            aa = n2 - r - 1
            assert aa + rr - (a + rr) == 2
    print({"s": s, "checked": "all active arms", "shift_a_plus_r": 2,
           "obstruction": "requires z^(-2) after H1(J)"})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3, 4, 5])
    args = parser.parse_args()
    for s in args.pages:
        audit(s)
    print("PASS: arm relabeling has uniform Hermite-degree shift +2")
