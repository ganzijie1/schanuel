#!/usr/bin/env python3
"""Audit the exact centre/endpoint split on coupled Newton pages.

This checker does not replace the prefix-surjectivity computation.  It
isolates the part of every page that is solved by the new q0=q shell and
the residual endpoint problem carried by the old boundary.  It also
constructs the canonical two-column collision circuits in the new shell.
"""

from __future__ import annotations

import argparse
import importlib.util
from collections import Counter, defaultdict
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COUPLED = load("check-coupled-newton-shell-elimination.py", "coupled_pages")


def leading_label(column):
    i, j, u, v = column
    return i - j + u - v


def shell_data(labels, columns):
    rows = defaultdict(list)
    shells = defaultdict(list)
    for q, n in labels:
        rows[q].append(n)
    for column in columns:
        shells[COUPLED.valuation(column)].append(column)
    return rows, shells


def primitive_collision(reference, column):
    """Primitive two-term kernel vector, returned as coefficient pair."""
    r0 = min(reference[0], reference[1])
    r1 = min(column[0], column[1])
    if r0 <= r1:
        return 2 ** (r1 - r0), -1
    return 1, -(2 ** (r0 - r1))


def collision_audit(q, shell):
    groups = defaultdict(list)
    for column in shell:
        groups[leading_label(column)].append(column)
    circuits = []
    for n, group in sorted(groups.items()):
        reference = group[0]
        for column in group[1:]:
            a, b = primitive_collision(reference, column)
            r0 = min(reference[0], reference[1])
            r1 = min(column[0], column[1])
            # q! cancels, so this is the exact leading-row identity.
            assert a * 2 ** r0 + b * 2 ** r1 == 0
            circuits.append((n, reference, column, a, b))
    assert len(circuits) == len(shell) - len(groups)
    return groups, circuits


def interval(values):
    values = sorted(values)
    if not values:
        return None
    return values[0], values[-1], len(values), values == list(range(values[0], values[-1] + 1))


def report(L: int):
    _Q, labels, columns = COUPLED.data(L)
    pages = COUPLED.page_ledger(L, labels, columns)
    rows, shells = shell_data(labels, columns)
    answer = []
    previous_boundary = 0
    for page in pages:
        q = page["q"]
        groups, circuits = collision_audit(q, shells[q])
        row_set = set(rows[q])
        diagonal_set = set(groups)
        assert diagonal_set <= row_set
        endpoint_set = row_set - diagonal_set
        pure_new_kernel = len(circuits)
        assert pure_new_kernel == page["new_columns"] - len(diagonal_set)
        assert page["boundary_after"] - previous_boundary == (
            page["new_columns"] - page["new_rows"]
        )
        answer.append({
            "q": q,
            "c": page["new_columns"],
            "r": page["new_rows"],
            "S": page["boundary_after"],
            "surplus_growth": page["boundary_after"] - previous_boundary,
            "diagonal_rank": len(diagonal_set),
            "endpoint_rank_needed": len(endpoint_set),
            "pure_new_2_circuits": pure_new_kernel,
            "predicted_coupled_remainder_if_onto": (
                page["boundary_after"] - pure_new_kernel
            ),
            "rows": interval(row_set),
            "diagonal_labels": interval(diagonal_set),
        })
        previous_boundary = page["boundary_after"]

    # Before the final lexicographic truncation, the post-defect shells have
    # a uniform centre interval.  This is asserted as a finite audit here;
    # the accompanying note does not promote it to an all-L theorem.
    clean = []
    for page in answer:
        q = page["q"]
        if 2 * L + 2 <= q <= 4 * L - 1:
            rho = q + L - 2
            alpha = 5 * L - q
            assert page["rows"] == (-rho, rho, 2 * rho + 1, True)
            assert page["diagonal_labels"] == (-alpha, alpha, 2 * alpha + 1, True)
            assert page["endpoint_rank_needed"] == 4 * (q - 2 * L - 1)
            clean.append(q)
    return answer, clean


def compact(L: int, pages, clean):
    return {
        "L": L,
        "clean_endpoint_pages": clean,
        "c": [p["c"] for p in pages],
        "r/page_rank_if_onto": [p["r"] for p in pages],
        "S": [p["S"] for p in pages],
        "surplus_growth": [p["surplus_growth"] for p in pages],
        "diagonal_rank": [p["diagonal_rank"] for p in pages],
        "endpoint_rank_needed": [p["endpoint_rank_needed"] for p in pages],
        "pure_new_2_circuits": [p["pure_new_2_circuits"] for p in pages],
        "predicted_coupled_remainder_if_onto": [
            p["predicted_coupled_remainder_if_onto"] for p in pages
        ],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[2, 3, 4, 5])
    args = parser.parse_args()
    for degree in args.degrees:
        pages, clean = report(degree)
        print(compact(degree, pages, clean), flush=True)
    print("PASS: exact centre/endpoint ledger and primitive 2-circuits")
