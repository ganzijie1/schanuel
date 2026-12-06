#!/usr/bin/env python3
"""Pure-integer interval model for the normalized missing-chart columns."""

from __future__ import annotations

import argparse
from collections import defaultdict


def aligned_slice_labels(s, U):
    D = 2 * s + 1
    groups = defaultdict(list)
    for p in range(s):
        left = p + 2 - D
        groups[left].append((p, "odd"))
        for lam in range(left + 1, left + U + 1):
            groups[lam].append((p, "even"))
            groups[lam].append((p, "odd"))
        groups[left + U + 1].append((p, "right"))
    return groups


def normalized_intervals(s):
    L = (2 * s * s - s + 3) // 2
    groups = aligned_slice_labels(s, L - 1)
    intervals = []
    for lam, labels in groups.items():
        size = len(labels)
        has_right = any(kind == "right" for _p, kind in labels)
        even_count = sum(kind == "even" for _p, kind in labels)
        odd_count = sum(kind == "odd" for _p, kind in labels)
        extra_odd = not has_right and odd_count == even_count + 1
        minimum = 1 if size == 1 and extra_odd else 0
        for index in range(size):
            low_degree = minimum + index
            if has_right:
                high_degree = 2 * s + 1
            elif extra_odd and size > 1 and index == size - 1:
                high_degree = low_degree + 3
            else:
                high_degree = low_degree + 2
            intervals.append((2 * lam - 2 + low_degree,
                              2 * lam - 2 + high_degree,
                              lam))
    assert len(intervals) == 2 * s * L
    return intervals


def audit(s, detail=False):
    D = 2 * s + 1
    L0 = D - 1
    B = s * s + 3 * s + 1
    K = s * (s + 1)
    width = 2 * s - 2
    T = 4 * s + 2
    maximum_degree = 2 * s * (s + 2) + 1
    reserved = {(D + u, 2 * D + b)
                for u in range(K) for b in range(width)}
    rows = []
    for degree in range(T, maximum_degree + 1):
        for q in range(B):
            if (q, degree) in reserved:
                continue
            H = 2 * q - L0 - degree
            rows.append((H, q, degree))
    rows.sort()
    used = [False] * len(rows)
    chosen = []
    assignments = []
    for low, high, lam in sorted(normalized_intervals(s),
                                 key=lambda item: (item[1], item[0], item[2])):
        selected = -1
        for i, (H, q, degree) in enumerate(rows):
            if used[i] or H < low:
                continue
            if H > high:
                break
            level = q - L0 - H + lam
            if level >= 1:
                selected = i
                break
        assert selected >= 0, (s, low, high, lam)
        used[selected] = True
        chosen.append((rows[selected][1], rows[selected][2]))
        if detail:
            assignments.append(((low, high, lam), rows[selected]))
    by_degree = defaultdict(list)
    for q, degree in chosen:
        by_degree[degree].append(q)
    report = {"s": s, "columns": len(chosen),
            "perfect_integer_interval_matching": True,
            "degree_slices": [(degree, min(qs), max(qs), len(qs))
                              for degree, qs in sorted(by_degree.items())]}
    if detail:
        report["assignments"] = assignments
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4, 5])
    parser.add_argument("--detail", action="store_true")
    args = parser.parse_args()
    for order in args.s:
        print(audit(order, args.detail), flush=True)
