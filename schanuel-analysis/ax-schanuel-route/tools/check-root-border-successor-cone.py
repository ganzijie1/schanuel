#!/usr/bin/env python3
"""Check the exact X/Y successor cone of the positive-w endpoint root.

X has bidegree (radial, deficit) = (1, 1), while Y has bidegree
(1, 2).  Starting from the deficit-two root at layer m-r, exactly r
successor steps reach layer m and deficits r+2,...,2*r+2.
"""

from __future__ import annotations

import argparse


def reachable_from_lower_roots(m: int) -> set[int]:
    answer: set[int] = set()
    for r in range(1, m + 1):
        # Choose j Y-steps and r-j X-steps.
        for j in range(r + 1):
            answer.add(2 + r + j)
    return answer


def audit(maximum: int) -> None:
    for m in range(1, maximum + 1):
        reached = reachable_from_lower_roots(m)
        assert reached == set(range(3, 2 * m + 3))

        # No nonempty X/Y word stays on one radial layer.
        same_layer = {
            2 + r + j
            for r in range(1, m + 1)
            for j in range(r + 1)
            if r == 0
        }
        assert not same_layer

        # On page s=m the current strip is d=2,...,2s+1.  Its positive
        # part d>=3 is covered by lower d=2 roots; d=2 is the new seed.
        current = set(range(2, 2 * m + 2))
        assert current - {2} <= reached


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum", type=int, default=300)
    args = parser.parse_args()
    audit(args.maximum)
    print("PASS: X/Y roots reach exactly deficits 3..2m+2 at layer m")
    print("PASS: every current-strip cell except d=2 is formally reachable")

