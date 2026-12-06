#!/usr/bin/env python3
"""Audit the explicit low-row cascade inside the cross-depth shell.

The first three layers reproduce the three intervals guessed from s<=4.
At s=5 the j=3 layer activates and supplies the two missing weights 7,8.
This checker deliberately reports the full intersection dimension, so a
candidate family can never be mistaken for a spanning family merely because
its own rows are independent.
"""

import argparse
import importlib.util
from functools import lru_cache
from math import factorial
from pathlib import Path

from flint import nmod_mat


def load_ledger():
    path = Path(__file__).with_name("check-cross-depth-lift-ledger.py")
    spec = importlib.util.spec_from_file_location("cross_depth_ledger", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


LEDGER = load_ledger()


def add_scaled(left, scalar, right, prime):
    return [(x + scalar * y) % prime for x, y in zip(left, right)]


def audit(s, prime=1_000_003, raw=False):
    D = 2 * s + 1
    B = s * s + 3 * s + 1
    J = B + s
    d0 = 2 * s * s + 10 * s + 2
    types = tuple(
        (a, r, v)
        for a in range(D + 1)
        for r in range(a + 1)
        for v in range((D - a - r) // 2 + 1)
    )
    width = B * len(types)

    @lru_cache(None)
    def newton(kind_index, deficit, degree):
        if degree < 0:
            return 0
        answer = 0
        for k in range(degree + 1):
            value = LEDGER.coefficient(types[kind_index], deficit, k, prime)
            if value:
                answer += (
                    value
                    * factorial(k)
                    * LEDGER.stirling1(degree, k)
                    * pow(factorial(degree), -1, prime)
                )
        return answer % prime

    @lru_cache(None)
    def row(q, d):
        values = [0] * width
        for u in range(min(B - 1, q) + 1):
            degree = q - u
            offset = u * len(types)
            for c, kind in enumerate(types):
                values[offset + c] = (
                    LEDGER.coefficient(kind, d, degree, prime)
                    if raw
                    else newton(c, d, degree)
                )
        return values

    candidates = []
    labels = []

    # The top rim, present on every page.
    for weight in range(2, D + 1):
        candidates.append(row(D - weight, D))
        labels.append(("top", 0, weight, ((D - weight, D, 1),)))

    # Lower rims.  Odd levels have one Pascal boundary difference before
    # their ordinary interval begins.
    for level in range(1, D + 1):
        deficit = D - level
        lower_weight = s + 1 + (level + 1) // 2
        for weight in range(lower_weight, deficit + 1):
            q = deficit - weight
            candidates.append(row(q, deficit))
            labels.append(("ordinary", level, weight, ((q, deficit, 1),)))
        if level % 2:
            weight = s + (level + 1) // 2
            q = deficit - weight
            if q >= 1:
                vector = add_scaled(
                    row(q - 1, deficit - 1), -q, row(q, deficit), prime
                )
                candidates.append(vector)
                labels.append(
                    (
                        "boundary",
                        level,
                        weight,
                        ((q - 1, deficit - 1, 1), (q, deficit, -q)),
                    )
                )

    low0_rows = [
        row(q, d) for q in range(J) for d in range(D + 1)
    ]
    current_rows = [row(J, d) for d in range(2, D + 1)]
    intermediate_rows = [
        row(q, d)
        for d in range(D + 1, d0)
        for q in range((d - D + 1) // 2, J)
    ]

    candidate_rank = nmod_mat(candidates, prime).rank()
    rank_l0 = nmod_mat(low0_rows, prime).rank()
    rank_l = nmod_mat(low0_rows + current_rows, prime).rank()
    rank_e = nmod_mat(intermediate_rows, prime).rank()
    rank_l0e = nmod_mat(low0_rows + intermediate_rows, prime).rank()
    rank_le = nmod_mat(
        low0_rows + current_rows + intermediate_rows, prime
    ).rank()
    rank_ec = nmod_mat(intermediate_rows + candidates, prime).rank()
    old_intersection = rank_l0 + rank_e - rank_l0e
    full_intersection = rank_l + rank_e - rank_le

    weights = {}
    for _kind, _level, weight, _terms in labels:
        weights[weight] = weights.get(weight, 0) + 1

    return {
        "s": s,
        "prime": prime,
        "coordinates": "raw-t" if raw else "Newton-T",
        "source_dimension": width,
        "candidate_count": len(candidates),
        "candidate_rank": candidate_rank,
        "candidate_weight_multiplicities": weights,
        "rank_E": rank_e,
        "candidate_E_rank_excess": rank_ec - rank_e,
        "old_intersection_dimension": old_intersection,
        "full_intersection_dimension": full_intersection,
        "intersection_growth_after_current": (
            full_intersection - old_intersection
        ),
        "candidate_spans_old_intersection": (
            candidate_rank == old_intersection and rank_ec == rank_e
        ),
        "labels": labels,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3, 4, 5])
    parser.add_argument("--prime", type=int, default=1_000_003)
    parser.add_argument("--labels", action="store_true")
    parser.add_argument("--raw", action="store_true")
    args = parser.parse_args()
    for page in args.pages:
        report = audit(page, args.prime, raw=args.raw)
        if not args.labels:
            report.pop("labels")
        print(report, flush=True)
    print("PASS: explicit obstruction cascade audit completed")
