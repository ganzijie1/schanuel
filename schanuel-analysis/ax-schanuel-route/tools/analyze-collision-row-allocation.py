#!/usr/bin/env python3
"""Compare natural collision Ferrers rows with the selected terminal rows."""

from __future__ import annotations

import argparse
import collections
import importlib.util
from pathlib import Path


_PATH = Path(__file__).with_name("analyze-newton-staircase.py")
_SPEC = importlib.util.spec_from_file_location("newton_staircase", _PATH)
assert _SPEC is not None and _SPEC.loader is not None
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)


def profile(L: int, include_matching: bool = True):
    selected, data = _MODULE.selected_rows(L)
    selected_set = set(selected)
    groups = collections.defaultdict(list)
    for column in _MODULE.columns(L):
        e, r, k, ell = column
        groups[(r + k + ell, e + k - ell)].append(column)

    requested = collections.Counter()
    missing = []
    beyond_terminal = []
    for label, columns in groups.items():
        w, m = label
        k_min = min(column[2] for column in columns)
        ell_min = min(column[3] for column in columns)
        for _e, _r, k, ell in columns:
            a = k - k_min
            b = ell - ell_min
            row = (w + 2 * (a + b), m + 2 * (a - b))
            requested[row] += 1
            if row not in selected_set:
                missing.append((label, (a, b), row))
            if row[0] > data["jets"]:
                beyond_terminal.append((label, (a, b), row))

    exact_ferrers_groups = None
    invalid_assigned = []
    if include_matching:
        graph_columns, graph_rows, adjacency, _edge_h, _graph_data = _MODULE.graph(
            L, True
        )
        match_columns, _match_rows = _MODULE.hopcroft_karp(adjacency, len(graph_rows))
        assigned = collections.defaultdict(list)
        for column_index, row_index in enumerate(match_columns):
            e, r, k, ell = graph_columns[column_index]
            label = (r + k + ell, e + k - ell)
            row = graph_rows[row_index]
            delta_q = row[0] - label[0]
            delta_n = row[1] - label[1]
            if (delta_q + delta_n) % 4 or (delta_q - delta_n) % 4:
                pair = None
            else:
                pair = ((delta_q + delta_n) // 4, (delta_q - delta_n) // 4)
            assigned[label].append(pair)

        exact_ferrers_groups = 0
        for label, columns in groups.items():
            k_min = min(column[2] for column in columns)
            ell_min = min(column[3] for column in columns)
            expected = sorted(
                (column[2] - k_min, column[3] - ell_min) for column in columns
            )
            actual = sorted(assigned[label]) if None not in assigned[label] else []
            if actual == expected:
                exact_ferrers_groups += 1
            else:
                invalid_assigned.append((label, expected[:10], assigned[label][:10]))

    return {
        "L": L,
        "selected_rows": len(selected),
        "requested_with_multiplicity": sum(requested.values()),
        "requested_distinct": len(requested),
        "duplicate_excess": sum(requested.values()) - len(requested),
        "max_multiplicity": max(requested.values()),
        "missing_count": len(missing),
        "beyond_terminal_count": len(beyond_terminal),
        "first_missing": missing[:10],
        "first_beyond": beyond_terminal[:10],
        "terminal_order": data["jets"],
        "matching_exact_ferrers_groups": exact_ferrers_groups,
        "matching_group_count": len(groups),
        "first_nonferrers_matching_groups": invalid_assigned[:5],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=range(1, 9))
    parser.add_argument("--summary", action="store_true")
    parser.add_argument("--skip-matching", action="store_true")
    args = parser.parse_args()
    for degree in args.degrees:
        result = profile(degree, include_matching=not args.skip_matching)
        if args.summary:
            keys = (
                "L",
                "selected_rows",
                "requested_with_multiplicity",
                "requested_distinct",
                "duplicate_excess",
                "max_multiplicity",
                "missing_count",
                "beyond_terminal_count",
                "terminal_order",
                "matching_exact_ferrers_groups",
                "matching_group_count",
            )
            print(" ".join(f"{key}={result[key]}" for key in keys), flush=True)
        else:
            print(result, flush=True)
