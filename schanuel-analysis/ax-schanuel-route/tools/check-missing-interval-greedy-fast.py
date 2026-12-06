#!/usr/bin/env python3
"""Fast closed-capacity version of the missing-chart interval greedy."""

from __future__ import annotations

import argparse
from bisect import bisect_left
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
    intervals = []
    for lam, labels in aligned_slice_labels(s, L - 1).items():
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
    return sorted(intervals, key=lambda item: (item[1], item[0], item[2]))


def ceil_half(value):
    return -((-value) // 2)


def audit(s):
    D = 2 * s + 1
    L0 = D - 1
    B = s * s + 3 * s + 1
    K = s * (s + 1)
    width = 2 * s - 2
    T = 4 * s + 2
    maximum_degree = 2 * s * (s + 2) + 1
    available = {}

    def is_reserved_row(q, degree):
        return (D <= q < D + K
                and 2 * D <= degree < 2 * D + width)

    def eligible_q_values(H):
        lower = max(0, ceil_half(T + L0 + H))
        upper = min(B - 1, (maximum_degree + L0 + H) // 2)
        values = []
        for q in range(lower, upper + 1):
            degree = 2 * q - L0 - H
            if not is_reserved_row(q, degree):
                values.append(q)
        return values

    def q_list(H):
        if H not in available:
            available[H] = eligible_q_values(H)
        return available[H]

    all_intervals = normalized_intervals(s)
    chosen = []
    maximum_search_width = 0
    maximum_left_displacement = 0
    maximum_right_slack = 0
    maximum_level_slack = 0
    left_displacement_histogram = defaultdict(int)
    displaced_by_lambda = defaultdict(int)
    displaced_lows_by_lambda = defaultdict(list)
    displaced_pairs_by_lambda = defaultdict(list)
    for low, high, lam in all_intervals:
        selected = None
        maximum_search_width = max(maximum_search_width, high - low + 1)
        for H in range(low, high + 1):
            values = q_list(H)
            threshold = L0 + H - lam + 1
            index = bisect_left(values, threshold)
            if index < len(values):
                q = values.pop(index)
                degree = 2 * q - L0 - H
                selected = (q, degree)
                maximum_left_displacement = max(maximum_left_displacement,
                                                H - low)
                maximum_right_slack = max(maximum_right_slack, high - H)
                maximum_level_slack = max(maximum_level_slack,
                                          q - threshold)
                left_displacement_histogram[H - low] += 1
                if H > low:
                    displaced_by_lambda[lam] += 1
                    displaced_lows_by_lambda[lam].append(low)
                    displaced_pairs_by_lambda[lam].append((low, H, q, degree))
                break
        assert selected is not None, (s, low, high, lam)
        chosen.append(selected)

    # Closed formula for every displaced column in the original greedy
    # matching.  All columns outside this terminal face must stay at low.
    a_formula = (s - 1) // 2
    L_formula = (2 * s * s - s + 3) // 2
    lambda_formula = L_formula - s - a_formula
    h_formula = 2 * L_formula - 2 * s - 2
    odd_terminal_formula_verified = False
    if s % 2 == 1:
        expected_displaced_pairs = defaultdict(list)
        for j in range(a_formula + 1):
            maximum_t = (2 * a_formula - 1 if j == 0
                         else 2 * (a_formula - j))
            for t in range(maximum_t, -1, -1):
                low = h_formula - t
                if j == 0:
                    if t >= a_formula:
                        H = h_formula - 2 * (t - a_formula)
                        q = B - 1
                    else:
                        H = h_formula + 1
                        q = B - 1 - t
                else:
                    m = a_formula - j
                    if t >= m:
                        H = h_formula + 2 * j
                        q = B - 1 - (t - m)
                    else:
                        H = h_formula + 2 * j + 1
                        q = B - 1 - t
                degree = 2 * q - L0 - H
                expected_displaced_pairs[lambda_formula + j].append(
                    (low, H, q, degree))
        assert dict(expected_displaced_pairs) == dict(displaced_pairs_by_lambda), (
            s, dict(expected_displaced_pairs), dict(displaced_pairs_by_lambda))
        odd_terminal_formula_verified = True

    # Alternative explicit construction: reserve the terminal triangle at
    # its bottom labels, using (x,y)=(j,-t), then greedily match the rest.
    a = (s - 1) // 2
    L = (2 * s * s - s + 3) // 2
    Lambda = L - s - a
    Hstar = 2 * L - 2 * s - 2
    terminal_keys = set()
    terminal_rows = set()
    terminal_assignment = {}
    for j in range(a + 1):
        maximum_t = 2 * a - 1 if j == 0 else 2 * (a - j)
        for t in range(maximum_t + 1):
            low = Hstar - t
            terminal_keys.add((Lambda + j, low))
            q = B - 1 - j
            degree = 2 * q - L0 - low
            assert T <= degree <= maximum_degree
            assert not is_reserved_row(q, degree)
            terminal_rows.add((low, q, degree))
            terminal_assignment[(Lambda + j, low)] = (low, q, degree)
    assert len(terminal_keys) == a * (a + 2)
    assert len(terminal_rows) == len(terminal_keys)
    keyed_intervals = defaultdict(list)
    for interval in all_intervals:
        low, _high, lam = interval
        keyed_intervals[(lam, low)].append(interval)
    terminal_intervals = []
    for key in terminal_keys:
        assert len(keyed_intervals[key]) == 1, (s, key, keyed_intervals[key])
        terminal_intervals.append(keyed_intervals[key][0])
    for low, high, lam in terminal_intervals:
        row_H, q, _degree = terminal_assignment[(lam, low)]
        assert row_H == low
        assert low <= row_H <= high
        assert q - L0 - row_H + lam >= 1

    alternative_available = {}

    def alternative_q_list(H):
        if H not in alternative_available:
            alternative_available[H] = eligible_q_values(H)
            for row_H, q, _degree in terminal_rows:
                if row_H == H and q in alternative_available[H]:
                    alternative_available[H].remove(q)
        return alternative_available[H]

    alternative_chosen = []
    alternative_displacements = defaultdict(int)
    remaining_intervals = [interval for interval in all_intervals
                           if (interval[2], interval[0]) not in terminal_keys]
    for low, high, lam in remaining_intervals:
        selected = None
        for H in range(low, high + 1):
            values = alternative_q_list(H)
            threshold = L0 + H - lam + 1
            index = bisect_left(values, threshold)
            if index < len(values):
                q = values.pop(index)
                degree = 2 * q - L0 - H
                selected = (q, degree)
                alternative_displacements[H - low] += 1
                break
        assert selected is not None, ("terminal-first", s, low, high, lam)
        alternative_chosen.append(selected)
    assert len(alternative_chosen) + len(terminal_rows) == len(all_intervals)

    by_degree = defaultdict(list)
    for q, degree in chosen:
        by_degree[degree].append(q)
    return {"s": s, "columns": len(chosen),
            "perfect_integer_interval_matching": True,
            "terminal_bottom_matching_size": len(terminal_rows),
            "terminal_first_matching": True,
            "terminal_first_remaining_displacements":
                sorted(alternative_displacements.items()),
            "maximum_label_search_width": maximum_search_width,
            "maximum_left_displacement": maximum_left_displacement,
            "maximum_right_slack": maximum_right_slack,
            "maximum_level_slack": maximum_level_slack,
            "left_displacement_histogram":
                sorted(left_displacement_histogram.items()),
            "displaced_by_lambda": sorted(displaced_by_lambda.items()),
            "displaced_low_ranges_by_lambda": [
                (lam, min(values), max(values), len(values))
                for lam, values in sorted(displaced_lows_by_lambda.items())],
            "displaced_pairs_by_lambda": [
                (lam, values)
                for lam, values in sorted(displaced_pairs_by_lambda.items())],
            "odd_terminal_displacement_formula_verified":
                odd_terminal_formula_verified,
            "used_labels": len(available),
            "degree_slices": [(degree, min(qs), max(qs), len(qs))
                              for degree, qs in sorted(by_degree.items())]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4, 5])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
