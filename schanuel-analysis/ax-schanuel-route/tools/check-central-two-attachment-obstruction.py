#!/usr/bin/env python3
"""Minimal support-level obstruction to a universal two-attachment order.

The graph is the central DM packet at (s,n)=(6,5), extracted from the
corrected-WI audit.  A recursive two-attachment bordered order would require
the bipartite support graph to be 2-degenerate (remove a row or column of
degree at most two at every stage).  Its 2-core is nonempty.
"""

from __future__ import annotations


def two_core(rows: tuple[tuple[int, ...], ...]):
    row = {i: set(cols) for i, cols in enumerate(rows)}
    col = {j: {i for i, cols in row.items() if j in cols}
           for j in range(len(rows))}
    active_r, active_c = set(row), set(col)
    peel = []
    while True:
        candidates = [("r", i, len(row[i] & active_c)) for i in active_r]
        candidates += [("c", j, len(col[j] & active_r)) for j in active_c]
        low = next((x for x in candidates if x[2] <= 2), None)
        if low is None:
            break
        typ, value, degree = low
        peel.append((typ, value, degree))
        (active_r if typ == "r" else active_c).remove(value)
    return tuple(sorted(active_r)), tuple(sorted(active_c)), tuple(peel)


if __name__ == "__main__":
    # Rows/columns in the order of the actual (6,5) DM packet:
    # rows ((57,2),(59,4),(60,6),(61,6),(62,7));
    # columns ((1,2,0,0),(1,1,0,0),(1,1,0,1),(1,0,0,1),(1,0,0,2)).
    # The support is copied from the exact corrected-WI zero graph.
    support = ((1, 3), (0, 1, 2, 3, 4), (3, 4), (0, 1, 2), (0, 1, 2))
    core_r, core_c, peel = two_core(support)
    assert core_r and core_c
    assert core_r == (1, 3, 4)
    assert core_c == (0, 1, 2)
    print("peeled degree<=2 vertices:", peel)
    print("nonempty 2-core rows:", core_r)
    print("nonempty 2-core columns:", core_c)
    print("PASS: universal recursive two-attachment bordered ordering is false")
