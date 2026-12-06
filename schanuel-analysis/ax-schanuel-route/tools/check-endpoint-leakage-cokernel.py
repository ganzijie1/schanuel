#!/usr/bin/env python3
"""Audit the symbolic endpoint cokernel of the R/H cap channels."""

from __future__ import annotations

import argparse


def honest_types(D: int):
    return {(a, r, v)
            for a in range(D + 1)
            for r in range(a + 1)
            for v in range((D - a - r) // 2 + 1)}


def audit(maximum: int) -> None:
    for s in range(1, maximum + 1):
        D = 2 * s + 1
        honest = honest_types(D)
        survivors = []
        for a, r, v in honest:
            cap = a + r + 2 * v
            if r:
                predecessor = (a, r - 1, v)
                assert predecessor in honest
                assert sum((predecessor[0], predecessor[1],
                            2 * predecessor[2])) == cap - 1
            elif v:
                predecessor = (a + 1, r, v - 1)
                assert predecessor in honest
                assert sum((predecessor[0], predecessor[1],
                            2 * predecessor[2])) == cap - 1
            else:
                survivors.append((a, r, v))
        assert sorted(survivors) == [(a, 0, 0) for a in range(D + 1)]

        # For nu_m(u,a,r,v)=m-a+r+2u, every forward adjacent-cap
        # channel raises activation by exactly two.
        for u in range(3):
            for a, r, v in honest:
                m = a + r + 2 * v
                nu = m - a + r + 2 * u
                if (a + 1, r, v) in honest:
                    assert ((m + 1) - (a + 1) + r + 2 * (u + 1)
                            == nu + 2)  # S
                if (a, r + 1, v) in honest:
                    assert ((m + 1) - a + (r + 1) + 2 * u
                            == nu + 2)  # R
                if a and (a - 1, r, v + 1) in honest:
                    assert ((m + 1) - (a - 1) + r + 2 * u
                            == nu + 2)  # H


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum", type=int, default=30)
    args = parser.parse_args()
    audit(args.maximum)
    print("PASS: endpoint R/H cokernel is exactly the pure-a axis")
    print("PASS: reverse cap contraction lowers activation by exactly two")
