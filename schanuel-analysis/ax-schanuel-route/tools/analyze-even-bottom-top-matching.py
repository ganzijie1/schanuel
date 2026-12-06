#!/usr/bin/env python3
"""Test the terminal-bottom plus descending-top construction for even s."""

from __future__ import annotations

import argparse
from collections import defaultdict
import importlib.util
from pathlib import Path

_SOURCE = Path(__file__).with_name("check-missing-interval-greedy-fast.py")
_SPEC = importlib.util.spec_from_file_location("missing_interval_fast", _SOURCE)
assert _SPEC is not None and _SPEC.loader is not None
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)
normalized_intervals = _MODULE.normalized_intervals


def audit(s: int):
    assert s >= 2 and s % 2 == 0
    a = (s - 2) // 2
    D = 2 * s + 1
    L0 = 2 * s
    B = s * s + 3 * s + 1
    K = s * (s + 1)
    width = 2 * s - 2
    T = 4 * s + 2
    M = 2 * s * (s + 2) + 1
    L = (2 * s * s - s + 3) // 2
    Lambda = L - s - a
    Hstar = 2 * L - 2 * s - 2

    terminal_keys = set()
    terminal_rows = set()
    for j in range(a + 1):
        maximum_t = 2 * a - 1 if j == 0 else 2 * (a - j)
        for t in range(maximum_t + 1):
            H = Hstar - t
            terminal_keys.add((Lambda + j, H))
            terminal_rows.add((H, B - 1 - j))

    columns_by_H = defaultdict(list)
    high_by_key = {}
    for low, high, lam in normalized_intervals(s):
        if (lam, low) not in terminal_keys:
            columns_by_H[low].append((lam, L0 + low - lam + 1))
            high_by_key[(lam, low)] = high

    failures = defaultdict(int)
    repaired_failures = defaultdict(int)
    minimum_threshold_slack = None
    minimum_degree_slack = None
    maximum_effective_rank_by_h = defaultdict(int)
    reserved_failure_profile = defaultdict(int)
    repaired_minimum_threshold_slack = None
    diagonal_lift_failures = defaultdict(int)
    diagonal_lift_rows = set(terminal_rows)
    diagonal_records = []
    for H, columns in columns_by_H.items():
        upper = min(B - 1, (M + L0 + H) // 2)
        q = upper
        for lam, threshold in sorted(columns):
            while (H, q) in terminal_rows:
                q -= 1
            effective_rank = upper - q
            maximum_effective_rank_by_h[Hstar - H] = max(
                maximum_effective_rank_by_h[Hstar - H], effective_rank)
            degree = 2 * q - L0 - H
            minimum_threshold_slack = (
                q - threshold if minimum_threshold_slack is None
                else min(minimum_threshold_slack, q - threshold))
            minimum_degree_slack = (
                degree - 6 * s if minimum_degree_slack is None
                else min(minimum_degree_slack, degree - 6 * s))
            if q < threshold:
                failures["threshold"] += 1
            if not (0 <= q < B):
                failures["q_range"] += 1
            if not (T <= degree <= M):
                failures["tail_range"] += 1
            if (D <= q < D + K
                    and 2 * D <= degree < 2 * D + width):
                failures["reserved"] += 1
                reserved_failure_profile[(Hstar - H, 6 * s - degree)] += 1
            q -= 1

        q = upper
        for lam, threshold in sorted(columns):
            while (H, q) in terminal_rows:
                q -= 1
            degree = 2 * q - L0 - H
            reserved = (D <= q < D + K
                        and 2 * D <= degree < 2 * D + width)
            diagonal_records.append(
                (lam, H, high_by_key[(lam, H)], q, degree, reserved))
            if reserved:
                delta = 6 * s - degree
                lifted_H = H + delta
                lifted_q = q + delta
            else:
                delta = 0
                lifted_H = H
                lifted_q = q
            lifted_degree = 2 * lifted_q - L0 - lifted_H
            lifted_row = (lifted_H, lifted_q)
            if lifted_row in diagonal_lift_rows:
                diagonal_lift_failures["collision"] += 1
            diagonal_lift_rows.add(lifted_row)
            if lifted_H > high_by_key[(lam, H)]:
                diagonal_lift_failures["column_interval"] += 1
            lifted_threshold = L0 + lifted_H - lam + 1
            if lifted_q < lifted_threshold:
                diagonal_lift_failures["threshold"] += 1
            if not (0 <= lifted_q < B):
                diagonal_lift_failures["q_range"] += 1
            if not (T <= lifted_degree <= M):
                diagonal_lift_failures["tail_range"] += 1
            if (D <= lifted_q < D + K
                    and 2 * D <= lifted_degree < 2 * D + width):
                diagonal_lift_failures["reserved"] += 1
            q -= 1

        q = upper
        for lam, threshold in sorted(columns):
            while True:
                degree = 2 * q - L0 - H
                reserved = (D <= q < D + K
                            and 2 * D <= degree < 2 * D + width)
                if (H, q) not in terminal_rows and not reserved:
                    break
                q -= 1
            degree = 2 * q - L0 - H
            repaired_minimum_threshold_slack = (
                q - threshold if repaired_minimum_threshold_slack is None
                else min(repaired_minimum_threshold_slack, q - threshold))
            if q < threshold:
                repaired_failures["threshold"] += 1
            if not (0 <= q < B):
                repaired_failures["q_range"] += 1
            if not (T <= degree <= M):
                repaired_failures["tail_range"] += 1
            q -= 1

    cascade_failures = defaultdict(int)
    cascade_rows = set(terminal_rows)
    bad_records = []
    for lam, H, high, q, degree, reserved in diagonal_records:
        if reserved:
            bad_records.append((lam, H, high, q, degree))
        else:
            row = (H, q)
            if row in cascade_rows:
                cascade_failures["base_collision"] += 1
            cascade_rows.add(row)
    maximum_extra_lift = 0
    cascade_assignments = []
    for lam, H, high, q, degree in sorted(
            bad_records,
            key=lambda item: (item[2] - item[1] - (6 * s - item[4]),
                              item[1], item[0])):
        delta = 6 * s - degree
        extra = 0
        while ((H + delta + extra, q + delta + extra)
               in cascade_rows):
            extra += 1
        lifted_H = H + delta + extra
        lifted_q = q + delta + extra
        lifted_degree = 2 * lifted_q - L0 - lifted_H
        maximum_extra_lift = max(maximum_extra_lift, extra)
        cascade_assignments.append(
            (Hstar - H, delta, high - H - delta, extra))
        if lifted_H > high:
            cascade_failures["column_interval"] += 1
        if not (0 <= lifted_q < B):
            cascade_failures["q_range"] += 1
        if lifted_q < L0 + lifted_H - lam + 1:
            cascade_failures["threshold"] += 1
        if not (T <= lifted_degree <= M):
            cascade_failures["tail_range"] += 1
        cascade_rows.add((lifted_H, lifted_q))

    boundary_profile = sorted(maximum_effective_rank_by_h.items())
    expected_bad_cells = {
        (h, delta)
        for h in range(2 * a)
        for delta in range(1, 2 * a - h + 1)
        if delta % 2 == h % 2
    }
    actual_bad_cells = {(h, delta)
                        for h, delta, _count
                        in [(h, deficit, count)
                            for (h, deficit), count
                            in reserved_failure_profile.items()]}
    assert actual_bad_cells == expected_bad_cells
    assert all(count == 1 for count in reserved_failure_profile.values())
    assert all(capacity == 2 * h + 3 and extra == h
               for h, _delta, capacity, extra in cascade_assignments)
    return {
        "s": s,
        "columns": sum(len(v) for v in columns_by_H.values())
                   + len(terminal_keys),
        "terminal_size": len(terminal_keys),
        "even_terminal_bottom_top_matching": not failures,
        "failures": dict(failures),
        "minimum_threshold_slack": minimum_threshold_slack,
        "minimum_degree_above_6s": minimum_degree_slack,
        "reserved_failure_profile":
            sorted((h, deficit, count)
                   for (h, deficit), count
                   in reserved_failure_profile.items()),
        "repaired_skip_reserved_matching": not repaired_failures,
        "repaired_failures": dict(repaired_failures),
        "repaired_minimum_threshold_slack":
            repaired_minimum_threshold_slack,
        "diagonal_lift_matching": not diagonal_lift_failures,
        "diagonal_lift_failures": dict(diagonal_lift_failures),
        "cascade_diagonal_lift_matching": not cascade_failures,
        "cascade_failures": dict(cascade_failures),
        "maximum_extra_lift": maximum_extra_lift,
        "cascade_assignments":
            cascade_assignments if s <= 12 else None,
        "closed_bad_triangle_formula_verified": True,
        "boundary_profile_head": boundary_profile[:12],
        "boundary_profile_tail": boundary_profile[-12:],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 4, 6, 8])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
