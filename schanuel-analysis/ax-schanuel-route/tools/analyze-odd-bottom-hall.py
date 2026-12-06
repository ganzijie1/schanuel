#!/usr/bin/env python3
"""Audit the fixed-H Ferrers inequalities after odd terminal displacement."""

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
ceil_half = _MODULE.ceil_half
normalized_intervals = _MODULE.normalized_intervals


def audit(s: int):
    assert s >= 3 and s % 2 == 1
    a = (s - 1) // 2
    D = 2 * s + 1
    L0 = D - 1
    B = s * s + 3 * s + 1
    K = s * (s + 1)
    width = 2 * s - 2
    T = 4 * s + 2
    maximum_degree = 2 * s * (s + 2) + 1
    L = (2 * s * s - s + 3) // 2
    Lambda = L - s - a
    Hstar = 2 * L - 2 * s - 2

    terminal_keys = set()
    terminal_rows = set()
    for j in range(a + 1):
        maximum_t = 2 * a - 1 if j == 0 else 2 * (a - j)
        for t in range(maximum_t, -1, -1):
            low = Hstar - t
            terminal_keys.add((Lambda + j, low))
            if j == 0:
                if t >= a:
                    H = Hstar - 2 * (t - a)
                    q = B - 1
                else:
                    H = Hstar + 1
                    q = B - 1 - t
            else:
                m = a - j
                if t >= m:
                    H = Hstar + 2 * j
                    q = B - 1 - (t - m)
                else:
                    H = Hstar + 2 * j + 1
                    q = B - 1 - t
            terminal_rows.add((H, q))

    all_columns_by_H = defaultdict(list)
    for low, _high, lam in normalized_intervals(s):
        all_columns_by_H[low].append(lam)
    rank_excess_keys = set()
    for H, lambdas in all_columns_by_H.items():
        for rank, lam in enumerate(sorted(lambdas)):
            if H + 2 * rank > Hstar:
                rank_excess_keys.add((lam, H))
    rank_excess_symmetric_difference = len(rank_excess_keys ^ terminal_keys)

    thresholds_by_H = defaultdict(list)
    nonterminal_columns = []
    for low, _high, lam in normalized_intervals(s):
        if (lam, low) not in terminal_keys:
            threshold = L0 + low - lam + 1
            thresholds_by_H[low].append(threshold)
            nonterminal_columns.append((lam, low, threshold))

    def affine_failures(shift):
        failures = defaultdict(int)
        rows_seen = set()
        for _lam, low, threshold in nonterminal_columns:
            q = threshold + shift
            degree = 2 * q - L0 - low
            row = (low, q)
            if row in rows_seen:
                failures["collision"] += 1
            rows_seen.add(row)
            if not (0 <= q < B):
                failures["q_range"] += 1
            if not (T <= degree <= maximum_degree):
                failures["tail_range"] += 1
            if (D <= q < D + K
                    and 2 * D <= degree < 2 * D + width):
                failures["reserved"] += 1
            if row in terminal_rows:
                failures["terminal_collision"] += 1
        return failures

    affine_failure_reasons = affine_failures(s + 1)
    shift_window = range(max(0, 3 * s - 5), 3 * s + 6)
    valid_constant_shifts = [shift for shift in shift_window
                             if not affine_failures(shift)]
    lambda_mu_values = []
    mu_values = []
    for lam, low, _threshold in nonterminal_columns:
        mu = low - 2 * lam + 2
        lambda_mu_values.append(lam + mu)
        mu_values.append(mu)

    top_rank_failures = defaultdict(int)
    columns_by_H = defaultdict(list)
    for lam, low, threshold in nonterminal_columns:
        columns_by_H[low].append((lam, threshold))
    top_rank_minimum_slack = None
    top_skip_failures = defaultdict(int)
    top_skip_minimum_slack = None
    effective_rank_boundary_margin = None
    for H, columns in columns_by_H.items():
        upper = min(B - 1, (maximum_degree + L0 + H) // 2)
        for rank, (lam, threshold) in enumerate(sorted(columns)):
            q = upper - rank
            degree = 2 * q - L0 - H
            top_rank_minimum_slack = (
                q - threshold if top_rank_minimum_slack is None
                else min(top_rank_minimum_slack, q - threshold))
            if q < threshold:
                top_rank_failures["threshold"] += 1
            if not (T <= degree <= maximum_degree):
                top_rank_failures["tail_range"] += 1
            if (D <= q < D + K
                    and 2 * D <= degree < 2 * D + width):
                top_rank_failures["reserved"] += 1
            if (H, q) in terminal_rows:
                top_rank_failures["terminal_collision"] += 1
        q_cursor = upper
        for lam, threshold in sorted(columns):
            while (H, q_cursor) in terminal_rows:
                q_cursor -= 1
            q = q_cursor
            q_cursor -= 1
            degree = 2 * q - L0 - H
            effective_rank = upper - q
            if upper == B - 1:
                boundary_margin = Hstar + 2 * a - H - 2 * effective_rank
                effective_rank_boundary_margin = (
                    boundary_margin if effective_rank_boundary_margin is None
                    else min(effective_rank_boundary_margin, boundary_margin))
                if boundary_margin < 0:
                    top_skip_failures["rank_boundary"] += 1
            top_skip_minimum_slack = (
                q - threshold if top_skip_minimum_slack is None
                else min(top_skip_minimum_slack, q - threshold))
            if q < threshold:
                top_skip_failures["threshold"] += 1
            if not (T <= degree <= maximum_degree):
                top_skip_failures["tail_range"] += 1
            if (D <= q < D + K
                    and 2 * D <= degree < 2 * D + width):
                top_skip_failures["reserved"] += 1

    def eligible(H):
        lower = max(0, ceil_half(T + L0 + H))
        upper = min(B - 1, (maximum_degree + L0 + H) // 2)
        answer = []
        for q in range(lower, upper + 1):
            degree = 2 * q - L0 - H
            reserved = (D <= q < D + K
                        and 2 * D <= degree < 2 * D + width)
            if not reserved and (H, q) not in terminal_rows:
                answer.append(q)
        return answer

    minimum_slack = None
    zero_slack_groups = []
    used_groups = 0
    for H, thresholds in sorted(thresholds_by_H.items()):
        rows = eligible(H)
        thresholds.sort()
        cursor = 0
        slacks = []
        for threshold in thresholds:
            while cursor < len(rows) and rows[cursor] < threshold:
                cursor += 1
            assert cursor < len(rows), (s, H, threshold)
            slacks.append(rows[cursor] - threshold)
            cursor += 1
        group_minimum = min(slacks)
        minimum_slack = (group_minimum if minimum_slack is None
                         else min(minimum_slack, group_minimum))
        used_groups += 1
        if group_minimum == 0:
            zero_slack_groups.append((H, len(thresholds),
                                      min(thresholds), max(thresholds)))

    return {
        "s": s,
        "fixed_H_groups": used_groups,
        "minimum_q_slack": minimum_slack,
        "zero_slack_group_count": len(zero_slack_groups),
        "zero_slack_head": zero_slack_groups[:8],
        "zero_slack_tail": zero_slack_groups[-8:],
        "odd_bottom_Hall_matching": True,
        "terminal_rank_excess_symmetric_difference":
            rank_excess_symmetric_difference,
        "affine_q_shift": s + 1,
        "affine_matching": not affine_failure_reasons,
        "affine_failure_reasons": dict(affine_failure_reasons),
        "valid_constant_shift_head": valid_constant_shifts[:8],
        "lambda_plus_mu_span":
            (min(lambda_mu_values), max(lambda_mu_values)),
        "mu_span": (min(mu_values), max(mu_values)),
        "shift_3s_minus_3_matching":
            not affine_failures(3 * s - 3),
        "top_rank_matching": not top_rank_failures,
        "top_rank_failures": dict(top_rank_failures),
        "top_rank_minimum_slack": top_rank_minimum_slack,
        "top_skip_terminal_matching": not top_skip_failures,
        "top_skip_failures": dict(top_skip_failures),
        "top_skip_minimum_slack": top_skip_minimum_slack,
        "effective_rank_boundary_margin": effective_rank_boundary_margin,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[3, 5, 7, 9])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
