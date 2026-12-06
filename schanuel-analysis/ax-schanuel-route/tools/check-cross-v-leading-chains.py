#!/usr/bin/env python3
"""Check the complete classification of cross-v leading-label collisions."""

from collections import defaultdict


def chart(s: int, v: int):
    q = s-v
    n = 2*q+1
    return ([(a, 0, v) for a in range(n+1)]
            + [(n-r, r, v) for r in range(1, q+1)]
            + [(n-r-1, r, v) for r in range(1, q+1)])


def audit(s: int):
    D = 2*s+1
    labels = defaultdict(list)
    for v in range(s+1):
        for a, r, vv in chart(s, v):
            labels[(r+v, a+r+2*v)].append((a, r, vv))

    repeated = {label: kinds for label, kinds in labels.items()
                if len(kinds) > 1}
    expected = {}
    for m in range(1, s+1):
        expected[(m, D)] = [(D-m-v, m-v, v) for v in range(m+1)]
        expected[(m, D-1)] = [(D-1-m-v, m-v, v)
                              for v in range(m+1)]
    assert repeated == expected

    for (m, d), kinds in repeated.items():
        # Exact coefficient at the minimal deficit is 2^r t^(r+v).
        assert {(r+v, 2**r) for _, r, v in kinds} == {
            (m, 2**(m-v)) for v in range(m+1)}
        assert d in (D-1, D)
    return {"s": s, "columns": sum(map(len, labels.values())),
            "distinct_labels": len(labels), "repeated_chains": len(repeated)}


if __name__ == "__main__":
    for s in range(1, 31):
        print(audit(s))
    print("PASS: every cross-v leading collision is one of the two top chains")
