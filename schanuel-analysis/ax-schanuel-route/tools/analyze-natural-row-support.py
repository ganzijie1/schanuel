#!/usr/bin/env python3
"""Summarize the support and multiplicities of natural Ferrers collision rows."""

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


def support(L: int):
    groups = collections.defaultdict(list)
    for e, r, k, ell in _MODULE.columns(L):
        groups[r + k + ell, e + k - ell].append((e, r, k, ell))

    rows = collections.Counter()
    for (w, m), columns in groups.items():
        k0 = min(column[2] for column in columns)
        ell0 = min(column[3] for column in columns)
        for _e, _r, k, ell in columns:
            a, b = k - k0, ell - ell0
            rows[w + 2 * (a + b), m + 2 * (a - b)] += 1
    return rows


def summarize(L: int):
    rows = support(L)
    by_q = collections.defaultdict(list)
    for (q, n), multiplicity in rows.items():
        by_q[q].append((n, multiplicity))
    slices = []
    for q in sorted(by_q):
        values = sorted(by_q[q])
        residues = sorted({n % 6 for n, _ in values})
        slices.append(
            (q, len(values), values[0][0], values[-1][0], residues,
             max(multiplicity for _, multiplicity in values))
        )
    histogram = collections.Counter(rows.values())
    return rows, slices, histogram


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("L", type=int)
    parser.add_argument("--slices", action="store_true")
    args = parser.parse_args()
    rows, slices, histogram = summarize(args.L)
    print(
        f"L={args.L} support={len(rows)} total={sum(rows.values())} "
        f"q_range={slices[0][0]}..{slices[-1][0]} "
        f"max_multiplicity={max(rows.values())}"
    )
    print("multiplicity_histogram=" + repr(sorted(histogram.items())))
    if args.slices:
        print("slices=(q,count,n_min,n_max,residues_mod_6,max_multiplicity)")
        for item in slices:
            print(item)
