#!/usr/bin/env python3
"""Audit the cyclic-length ledger behind the armwise tail-cut conjecture."""

from __future__ import annotations

import argparse


def audit(s: int):
    residual = [s * (s + 2) - m + 1
                for m in range(1, s + 1) for _branch in range(2)]
    if s % 2:
        quotient_length = (2 * s * s - s + 3) // 2
        quotient = [quotient_length] * (2 * s)
        cuts = [(5 * s - 2 * m - 1) // 2
                for m in range(1, s + 1) for _branch in range(2)]
    else:
        k = s // 2
        lower = (2 * s * s - s + 3) // 2
        quotient = []
        cuts = []
        for m in range(1, s + 1):
            length = lower + 1 if m <= k else lower
            cut = 5 * k - m - 1 if m <= k else 5 * k - m
            quotient.extend([length, length])
            cuts.extend([cut, cut])
    assert [residual[i] - cuts[i] for i in range(2 * s)] == quotient
    assert sum(residual) == s * (s + 1) * (2 * s + 1)
    assert sum(quotient) == s * (2 * s * s - s + 3)
    assert sum(cuts) == 2 * s * (2 * s - 1)
    return {"s": s, "residual_lengths": residual,
            "tail_cuts": cuts, "quotient_lengths": quotient}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=list(range(2, 9)))
    args = parser.parse_args()
    for value in args.s:
        print(audit(value))
