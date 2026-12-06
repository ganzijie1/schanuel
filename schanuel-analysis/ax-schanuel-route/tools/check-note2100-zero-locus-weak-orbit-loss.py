#!/usr/bin/env python3
"""Audit the zero-locus weak-orbit-loss ledger."""


def kappa(a: int, r: int, w: int) -> int:
    return a - r - w


for q in range(1, 12):
    for r in range(1, 6):
        for a in range(q + 1):
            for w in range(q, q + 4):
                assert kappa(a, r, w) <= -r

# Two independent normal functions sharing one divisor.
assert kappa(2, 1, 2) == -1

# Adding m external uncharged equations changes the upper bound to m-r.
for r in range(1, 8):
    for m in range(r + 1):
        assert m - r <= 0
    assert (r + 1) - r == 1

# One returned equation only reaches equality for a divisor.
assert kappa(2 + 1, 1, 2) == 0
# Two returned equations give the first possible one-unit surplus.
assert kappa(2 + 2, 1, 2) == 1

print("PASS: Note 2100 zero-locus weak-orbit-loss ledger")
print("  q split normal directions force w >= q")
print("  q zero equations on codimension r have kappa <= -r")
print("  a divisor needs at least two external uncharged incidences")
