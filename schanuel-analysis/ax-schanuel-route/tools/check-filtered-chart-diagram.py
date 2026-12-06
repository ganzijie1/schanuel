#!/usr/bin/env python3
"""Audit the diagonal-plus-two-arms filtered chart diagram."""


def closed_chart(q: int):
    n = 2*q+1
    return ([(a, 0) for a in range(n+1)]
            + [(n-r, r) for r in range(1, q+1)]
            + [(n-r-1, r) for r in range(1, q+1)])


def audit(q: int):
    n = 2*q+1
    got = sorted((a, a+r) for a, r in closed_chart(q))
    expected = sorted(
        [(a, a) for a in range(n+1)]
        + [(n-r, n) for r in range(1, q+1)]
        + [(n-r-1, n-1) for r in range(1, q+1)])
    assert got == expected
    excess = sorted(j-a for a, j in got)
    assert excess == sorted([0]*(n+1)
                            + [r for r in range(1, q+1) for _ in range(2)])
    return {"q": q, "size": len(got), "excess": excess}


if __name__ == "__main__":
    for q in range(9):
        print(audit(q))
    print("PASS: every filtered chart is one diagonal plus two arms")
