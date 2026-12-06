#!/usr/bin/env python3
"""Check the exact (1,3)-weighted endpoint Hilbert count against c_s."""

import argparse


def cascade_count(s):
    return (
        2 * s
        + sum(s + 1 - 3 * b for b in range(1, s // 3 + 1))
        + sum(s - 3 * b for b in range(0, (s - 2) // 3 + 1))
    )


def quasipolynomial(s):
    h, r = divmod(s, 3)
    if r == 0:
        return 3 * h * h + 7 * h
    if r == 1:
        return 3 * h * h + 9 * h + 2
    return 3 * h * h + 11 * h + 6


def audit(s):
    cells = [
        (epsilon, n, b)
        for epsilon in range(2)
        for n in range(2, s + 2)
        for b in range(n // 3 + 1)
    ]
    hilbert = len(cells)
    cascade = cascade_count(s)
    quasi = quasipolynomial(s)
    assert hilbert == cascade == quasi
    if s == 1:
        increment = hilbert
    else:
        previous = 2 * sum(n // 3 + 1 for n in range(2, s + 1))
        increment = hilbert - previous
    assert increment == 2 * ((s + 4) // 3)
    return {
        "s": s,
        "endpoint_standard_cells": hilbert,
        "cascade_count": cascade,
        "page_increment": increment,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=list(range(1, 301)))
    args = parser.parse_args()
    for page in args.pages:
        print(audit(page))
    print("PASS: endpoint (1,3)-Hilbert length equals the rim-cascade count")
