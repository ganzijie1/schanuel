#!/usr/bin/env python3
"""Distinguish the column nesting equivalent to K nesting from row nesting.

For E_m=C_m X and K_m=ker(E_m^T), the correct finite-dimensional
equivalence is

    K_m subset K_h  <=>  col(E_h) subset col(E_m).

The untransposed row-space inclusion used in Note 1118 is a different
statement and already fails on page two.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


PROBE = load("check-d2-single-point-probe.py", "nesting_probe")
SHELL = PROBE.SHELL
ACTUAL = PROBE.ACTUAL


def horizontal(a, b, prime: int):
    assert a.nrows() == b.nrows()
    answer = nmod_mat(a.nrows(), a.ncols() + b.ncols(), prime)
    for i in range(a.nrows()):
        for j in range(a.ncols()):
            answer[i, j] = a[i, j]
        for j in range(b.ncols()):
            answer[i, a.ncols() + j] = b[i, j]
    return answer


def vertical(a, b, prime: int):
    assert a.ncols() == b.ncols()
    answer = nmod_mat(a.nrows() + b.nrows(), a.ncols(), prime)
    for i in range(a.nrows()):
        for j in range(a.ncols()):
            answer[i, j] = a[i, j]
        for j in range(b.ncols()):
            answer[a.nrows() + i, j] = b[i, j]
    return answer


def audit(s: int, prime: int):
    B = s * s + 3 * s + 1
    R = 2 * (s + 1) ** 2
    lower_count = B * R
    raw0, _rows, _sources = SHELL.page_data(s, 0, prime)
    lower = SHELL.row_slice(raw0, 0, lower_count)
    X = PROBE.kernel_basis(lower, prime)
    levels = []
    for m in range(s):
        raw, _rows, _sources = SHELL.page_data(s, m, prime)
        levels.append(ACTUAL.normalized_boundary(
            raw, s, m, lower_count, prime) * X)

    reports = []
    for m in range(1, s):
        old, new = levels[m - 1], levels[m]
        # old columns lie in the span of new columns iff adjoining them
        # horizontally does not raise the rank of new.
        column_nesting = horizontal(new, old, prime).rank() == new.rank()
        # The unrelated row claim is tested by vertical concatenation.
        row_nesting = vertical(new, old, prime).rank() == new.rank()
        assert column_nesting
        assert not row_nesting
        reports.append({
            "s": s,
            "h": m - 1,
            "m": m,
            "rank_E_h": old.rank(),
            "rank_E_m": new.rank(),
            "column_nesting_equivalent_to_K_nesting": column_nesting,
            "untransposed_row_nesting": row_nesting,
        })
    return reports


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[2, 3, 4])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for s in args.pages:
        for report in audit(s, args.prime):
            print(report, flush=True)
    print("PASS: correct column nesting holds; untransposed row nesting fails")
