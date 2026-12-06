#!/usr/bin/env python3
"""Audit the residual Newton block after the uniform q=0 split.

This checker is combinatorial.  It records the row/column filtrations, the
leading-label collision classes and their one-row Smith factors, and the
three-branch Cech cover of the residual column set.  It does not assert that
the residual determinant is nonzero in arbitrary degree.
"""

from __future__ import annotations

import argparse
import importlib.util
import itertools
from collections import Counter, defaultdict
from math import factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


NEWTON = load("check-newton-amplitude-central-staircase.py", "residual_newton")
STAIR = NEWTON.STAIR


def labels(L: int):
    _B, Q, _G, _surplus = STAIR.ledger(L)
    answer = []
    for q in range(Q):
        left, right = STAIR.BASE.central_bounds(L, q)
        answer.extend((q, n) for n in range(left, right + 1))
    return answer


def eruv(column):
    i, j, u, v = column
    return i - j, min(i, j), u, v


def residual_data(L: int):
    B, Q, G, _surplus = STAIR.ledger(L)
    chosen = STAIR.staircase(L, G)
    transformed = [eruv(column) for column in chosen]
    zero = [z for z in transformed if z[1] + z[2] + z[3] == 0]
    residual = [z for z in transformed if z[1] + z[2] + z[3] > 0]
    assert len(zero) == B

    row_grades = Counter(q for q, _n in labels(L) if q > 0)
    column_grades = Counter(r + u + v for _e, r, u, v in residual)

    groups = defaultdict(list)
    for e, r, u, v in residual:
        groups[(r + u + v, e + u - v)].append((e, r, u, v))

    # At the first nonzero row of a column the coefficient is d! 2^r.
    # Hence a one-row collision block has Smith factor d! 2^min(r).
    smith = Counter()
    for (degree, _n), group in groups.items():
        entries = [factorial(degree) * 2 ** r for _e, r, _u, _v in group]
        invariant = min(entries)  # all quotients are powers of two
        assert invariant == factorial(degree) * 2 ** min(z[1] for z in group)
        smith[(degree, min(z[1] for z in group))] += 1

    active = {
        "r": {z for z in residual if z[1] > 0},
        "u": {z for z in residual if z[2] > 0},
        "v": {z for z in residual if z[3] > 0},
    }
    intersections = {}
    for size in (1, 2, 3):
        for subset in itertools.combinations("ruv", size):
            intersections["".join(subset)] = len(
                set.intersection(*(active[a] for a in subset)))
    union = set.union(*active.values())
    assert union == set(residual)
    euler = (sum(intersections[a] for a in "ruv")
             - sum(intersections[a] for a in ("ru", "rv", "uv"))
             + intersections["ruv"])
    assert euler == len(residual)

    histogram = Counter(len(group) for group in groups.values())
    return {
        "L": L,
        "B": B,
        "Q": Q,
        "residual_size": G - B,
        "row_grades": dict(sorted(row_grades.items())),
        "column_grades": dict(sorted(column_grades.items())),
        "leading_classes": len(groups),
        "leading_defect": len(residual) - len(groups),
        "largest_collision": max(histogram),
        "collision_histogram": dict(sorted(histogram.items())),
        "smith_classes_(degree,min_r)": dict(sorted(smith.items())),
        "cech_intersections": intersections,
    }


def smaller_L_counterexample():
    """Smallest positive comparison L=2 -> L-1=1 after deleting q=0."""
    rows_L2 = Counter(q for q, _n in labels(2))
    rows_L1 = Counter(q for q, _n in labels(1))
    # Shift the L=2 residual down by one q-degree.
    first = (rows_L2[1], rows_L1[0])
    assert first == (7, 3)
    # Four edge strands repair the first three counts, but not degree three.
    differences = [rows_L2[q + 1] - rows_L1[q] for q in range(4)]
    assert differences == [4, 4, 4, 8]
    return {
        "comparison": "shifted residual L=2 versus full L=1",
        "first_shell": first,
        "row_shell_differences_q'=0..3": differences,
        "conclusion": "not one smaller-L block, nor that block plus four fixed edge strands",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    args = parser.parse_args()
    for degree in args.degrees:
        print(residual_data(degree), flush=True)
    print({"minimal_recursion_counterexample": smaller_L_counterexample()}, flush=True)
    print("PASS: Newton residual Cech cover and recursion obstruction audited")
