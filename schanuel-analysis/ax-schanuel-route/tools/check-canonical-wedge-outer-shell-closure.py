#!/usr/bin/env python3
"""Audit outer low columns, outer high rows, and omitted-row closure."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC_W = importlib.util.spec_from_file_location(
    "wedge", HERE / "check-interior-canonical-wedge-minor.py")
assert SPEC_W is not None and SPEC_W.loader is not None
WEDGE = importlib.util.module_from_spec(SPEC_W)
SPEC_W.loader.exec_module(WEDGE)

SPEC_L = importlib.util.spec_from_file_location(
    "ladder", HERE / "check-primitive-wedge-unit-pivot-ladder.py")
assert SPEC_L is not None and SPEC_L.loader is not None
LADDER = importlib.util.module_from_spec(SPEC_L)
SPEC_L.loader.exec_module(LADDER)


def audit(s):
    width, last, all_rows, rows, old_columns, current_columns = WEDGE.parameters(s)
    old = WEDGE.rational_matrix(s, rows, old_columns)
    current = WEDGE.rational_matrix(s, rows, current_columns)
    coordinates = old.inv() * current
    _primitive, row_keys, column_keys = LADDER.primitive_data(s)
    m = s - 3

    # j=0 columns are the outer beta=0 shell of the next Ferrers board.
    outer_columns = []
    for _j, a in current_columns:
        delta = a % 2
        P = a // 2
        X = m + 1 - P
        outer_columns.append((delta, 0, P, X))
        assert P + X == m + 1

    # The first outer chain (P=0, X=m+1) is identically zero in the wedge.
    assert all(current[i, delta] == 0
               for i in range(current.nrows()) for delta in range(2))

    # The solved coordinates use only inner low-branch columns.
    high_rows = [i for i, key in enumerate(column_keys) if key[1] == 1]
    assert all(coordinates[i, j] == 0
               for i in high_rows for j in range(coordinates.ncols()))

    omitted = [row for row in all_rows if row not in rows]
    assert omitted == [(last, 2 * p) for p in range(s - 1)]
    # These are the outer beta=1 shell rows.
    outer_rows = []
    for r, t in omitted:
        u, d = t, r - t
        p = u // 2
        x = m + 1 - p
        outer_rows.append((u, d, 1, p, x))
        assert d == m - p + x + 1

    omitted_old = WEDGE.rational_matrix(s, omitted, old_columns)
    omitted_current = WEDGE.rational_matrix(s, omitted, current_columns)
    low_columns = [j for j, key in enumerate(column_keys) if key[1] == 0]
    assert all(omitted_old[i, j] == 0
               for i in range(omitted_old.nrows()) for j in low_columns)
    assert all(omitted_current[i, j] == 0
               for i in range(omitted_current.nrows())
               for j in range(omitted_current.ncols()))
    assert omitted_old * coordinates == omitted_current
    return {"s": s, "outer_low_columns": len(outer_columns),
            "outer_high_rows": len(outer_rows),
            "high_coordinate_entries": len(high_rows) * coordinates.ncols(),
            "omitted_closure": True}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[3, 4, 5, 6])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
