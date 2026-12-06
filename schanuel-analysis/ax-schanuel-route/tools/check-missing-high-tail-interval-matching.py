#!/usr/bin/env python3
"""Find a structural high-tail matching for the independent missing prefix."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict, deque


def transformed_columns(s, U):
    D = 2 * s + 1
    columns = []
    for p in range(s):
        left = p + 2 - D
        columns.append((left, p, "odd"))
        for lam in range(left + 1, left + U + 1):
            columns.append((lam, p, "even"))
            columns.append((lam, p, "odd"))
        columns.append((left + U + 1, p, "right"))
    return columns


def newton_columns(s, U):
    """Apply arm-depth Newton differences at every fixed (lambda, parity)."""
    original = transformed_columns(s, U)
    groups = defaultdict(list)
    right = []
    for lam, p, kind in original:
        if kind == "right":
            right.append((lam, p, kind, 0))
        else:
            groups[(lam, kind)].append(p)
    columns = []
    for (lam, kind), powers in sorted(groups.items()):
        powers.sort()
        assert powers == list(range(powers[0], powers[0] + len(powers)))
        for r, p in enumerate(powers):
            columns.append((lam, p, kind, r))
    columns.extend(right)
    assert len(columns) == len(original)
    return columns


def hopcroft_karp(adjacency, right_size):
    left_size = len(adjacency)
    pair_left = [-1] * left_size
    pair_right = [-1] * right_size
    distance = [0] * left_size

    def breadth_first():
        queue = deque()
        found = False
        for u in range(left_size):
            if pair_left[u] < 0:
                distance[u] = 0
                queue.append(u)
            else:
                distance[u] = -1
        while queue:
            u = queue.popleft()
            for v in adjacency[u]:
                mate = pair_right[v]
                if mate < 0:
                    found = True
                elif distance[mate] < 0:
                    distance[mate] = distance[u] + 1
                    queue.append(mate)
        return found

    def depth_first(u):
        for v in adjacency[u]:
            mate = pair_right[v]
            if mate < 0 or (distance[mate] == distance[u] + 1
                            and depth_first(mate)):
                pair_left[u] = v
                pair_right[v] = u
                return True
        distance[u] = -1
        return False

    matching = 0
    while breadth_first():
        for u in range(left_size):
            if pair_left[u] < 0 and depth_first(u):
                matching += 1
    return matching, pair_left


def audit(s):
    D = 2 * s + 1
    L0 = D - 1
    B = s * s + 3 * s + 1
    K = s * (s + 1)
    width = 2 * s - 2
    T = 4 * s + 2
    maximum_degree = 2 * s * (s + 2) + 1
    L = (2 * s * s - s + 3) // 2
    U = L - 1

    reserved = {(D + u, 2 * D + b)
                for u in range(K) for b in range(width)}
    rows = []
    rows_by_H = defaultdict(list)
    for degree in range(T, maximum_degree + 1):
        for q in range(B):
            if (q, degree) in reserved:
                continue
            H = 2 * q - L0 - degree
            row_id = len(rows)
            rows.append((H, q, degree))
            rows_by_H[H].append(row_id)

    columns = newton_columns(s, U)
    bottom_groups = defaultdict(list)
    adjacency = []
    edge_count = 0
    for lam, p, kind, newton_order in columns:
        if kind == "even":
            lower_H = 2 * lam - 2 + newton_order
            upper_H = 2 * lam + 2 * p
        elif kind == "odd":
            lower_H = 2 * lam - 1 + newton_order
            upper_H = 2 * lam + 2 * p + 1
        else:
            lower_H, upper_H = 2 * lam - 2, 2 * lam + 2 * p + 1
        bottom_groups[lower_H].append((lam, p, kind, newton_order))
        neighbors = []
        for H in range(lower_H, upper_H + 1):
            for row_id in rows_by_H.get(H, []):
                _H, q, _degree = rows[row_id]
                level = q - L0 - H + lam
                if level >= 1:
                    neighbors.append(row_id)
        assert neighbors
        adjacency.append(neighbors)
        edge_count += len(neighbors)

    matching, pair_left = hopcroft_karp(adjacency, len(rows))
    assert matching == len(columns)
    displacement = []
    displacement_by_arm = defaultdict(list)
    for column, row_id in zip(columns, pair_left):
        lam, p, kind, _newton_order = column
        H, _q, _degree = rows[row_id]
        top_H = 2 * lam + 2 * p + (0 if kind == "even" else 1)
        value = top_H - H
        displacement.append(value)
        displacement_by_arm[p].append((kind, value))
    matched_at_bottom = all(
        rows[row_id][0] == min(
            (2 * lam - 2 + newton_order
             if kind == "even" else
             2 * lam - 1 + newton_order
             if kind == "odd" else 2 * lam - 2),
            10 ** 9)
        for (lam, _p, kind, newton_order), row_id
        in zip(columns, pair_left))
    distinct_lambdas_in_bottom_blocks = all(
        len({column[0] for column in group}) == len(group)
        for group in bottom_groups.values())
    return {"s": s, "columns": len(columns), "rows": len(rows),
            "edges": edge_count, "perfect_matching": True,
            "matched_at_bottom_label": matched_at_bottom,
            "distinct_lambdas_in_bottom_blocks":
                distinct_lambdas_in_bottom_blocks,
            "maximum_top_displacement": max(displacement),
            "displacement_histogram": sorted(Counter(displacement).items()),
            "arm_displacement_histograms": [
                (p, sorted(Counter(values).items()))
                for p, values in sorted(displacement_by_arm.items())]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4, 5])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
