#!/usr/bin/env python3
"""Count candidate q-rows for each missing-chart high-tail chain label."""

from __future__ import annotations

import argparse
from collections import defaultdict


def transformed_columns(s, U):
    D = 2 * s + 1
    columns = []
    for m in range(1, s + 1):
        left = m + 1 - D
        even = 2 * m - 2
        odd = 2 * m - 1
        columns.append((left, odd, m, "left"))
        for lam in range(left + 1, left + U + 1):
            columns.append((lam, even, m, "bulk-even"))
            columns.append((lam, odd, m, "bulk-odd"))
        columns.append((left + U + 1, odd, m, "right"))
    return columns


def audit(s, U=None, detail=False):
    D = 2 * s + 1
    L0 = D - 1
    B = s * s + 3 * s + 1
    K = s * (s + 1)
    width = 2 * s - 2
    T = 4 * s + 2
    maximum_degree = 2 * s * (s + 2) + 1
    if U is None:
        U = (2 * s * s - s + 3) // 2 - 1

    groups = defaultdict(list)
    for column in transformed_columns(s, U):
        lam, j, _m, _kind = column
        groups[2 * lam + j].append(column)

    reserved = defaultdict(set)
    for u in range(K):
        for b in range(width):
            q = D + u
            degree = 2 * D + b
            H = 2 * q - L0 - degree
            reserved[H].add(q)

    deficits = []
    reports = []
    for H in sorted(groups):
        minimum_lambda = min(column[0] for column in groups[H])
        candidates = []
        for q in range(B):
            degree = 2 * q - L0 - H
            level = q - L0 - H + minimum_lambda
            if (T <= degree <= maximum_degree and level >= 1
                    and q not in reserved[H]):
                candidates.append(q)
        deficit = len(groups[H]) - len(candidates)
        if deficit > 0:
            deficits.append((H, len(groups[H]), len(candidates)))
        reports.append((H, len(groups[H]), len(candidates)))
    half_up = (s + 1) // 2
    predicted_total_deficit = half_up * (half_up + 1) + 1
    predicted_first_deficit = (2 * (U + 1) - 2 * s
                               - (1 if s % 2 == 0 else 3))
    assert sum(c - a for _h, c, a in deficits) == predicted_total_deficit
    assert deficits[0][0] == predicted_first_deficit
    odd_deficit = sum(c - a for h, c, a in deficits if h % 2)
    even_deficit = sum(c - a for h, c, a in deficits if h % 2 == 0)
    assert odd_deficit == (half_up + 1) * (half_up + 2) // 2
    assert even_deficit == (half_up - 1) * half_up // 2
    predicted_by_label = defaultdict(int)
    for i in range(half_up + 1):
        for j in range(i, half_up + 1):
            predicted_by_label[predicted_first_deficit + 2 * (i + j)] += 1
    for i in range(max(0, half_up - 1)):
        for j in range(i, half_up - 1):
            predicted_by_label[
                predicted_first_deficit + 5 + 2 * (i + j)] += 1
    actual_by_label = {h: c - a for h, c, a in deficits}
    assert actual_by_label == dict(predicted_by_label)
    terminal_columns = []
    for H, column_count, available_count in deficits:
        shortage = column_count - available_count
        terminal_columns.extend(
            sorted(groups[H], key=lambda x: (x[0], x[1]))[-shortage:])
    lambda0 = (U + 1) - s - half_up
    p0 = s - half_up - 1
    expected_terminal = {
        (lambda0 + i, 2 * (p0 + j) + 1)
        for i in range(half_up + 1)
        for j in range(i, half_up + 1)
    }
    expected_terminal.update({
        (lambda0 + 1 + i, 2 * (p0 + 2 + j))
        for i in range(max(0, half_up - 1))
        for j in range(i, half_up - 1)
    })
    assert {(lam, j) for lam, j, _m, _kind in terminal_columns} == \
        expected_terminal

    # Newton-normalized bottom cells.  For fixed lambda, r=j-i is the
    # successive least-degree offset after arm-depth differences.
    bottom_by_label = defaultdict(int)
    for i in range(half_up + 1):
        for j in range(i, half_up + 1):
            r = j - i
            G = 2 * (lambda0 + i) + (D - 3 + r)
            bottom_by_label[G] += 1
    for i in range(max(0, half_up - 1)):
        for j in range(i, half_up - 1):
            r = j - i
            G = 2 * (lambda0 + 1 + i) + (D - 3 + r)
            bottom_by_label[G] += 1
    report_by_label = {h: (c, a) for h, c, a in reports}
    bottom_slacks = {}
    for G, count in bottom_by_label.items():
        old_H = G - (D - 1)
        old_columns, old_available = report_by_label.get(old_H, (0, 0))
        surplus = max(0, old_available - old_columns)
        bottom_slacks[G] = surplus - count
    report = {"s": s, "U": U,
            "columns": sum(len(x) for x in groups.values()),
            "labels": len(groups), "deficits": deficits,
            "total_terminal_deficit": sum(c - a for _h, c, a in deficits),
            "predicted_total_deficit": predicted_total_deficit,
            "odd_even_deficit": (odd_deficit, even_deficit),
            "first_deficient_label": deficits[0][0],
            "bottom_label_minimum_slack": min(bottom_slacks.values()),
            "minimum_slack": min(a - c for _h, c, a in reports),
            "candidate_count_suffices": not deficits}
    if detail:
        report["terminal_columns_if_top_uses_small_lambda"] = [
            (H, sorted(groups[H], key=lambda x: (x[0], x[1]))[-(c - a):])
            for H, c, a in deficits]
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4, 5])
    parser.add_argument("--U", type=int)
    parser.add_argument("--detail", action="store_true")
    args = parser.parse_args()
    for order in args.s:
        print(audit(order, args.U, args.detail), flush=True)
