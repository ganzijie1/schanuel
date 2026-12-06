#!/usr/bin/env python3
"""Exact-Q audit of the universal rank-two terminal high tail."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import fmpq, fmpq_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "terminal", HERE / "check-base-terminal-schur-exact.py")
assert SPEC is not None and SPEC.loader is not None
TERMINAL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TERMINAL)


def audit(s):
    q = s - 1
    (source_labels, _target_labels, _terminal,
     _joined_labels, normalized_section) = TERMINAL.exact_terminal_schur(q)
    b, labels, rows, matrix = TERMINAL.exact_tail_matrix(q)
    previous = [i for i, label in enumerate(labels) if label[3] == 0]
    output = (TERMINAL.select_cols(matrix, previous)
              * TERMINAL.select_rows(normalized_section,
                                     list(range(len(previous)))))
    high_indices = [i for i, row in enumerate(rows)
                    if row[0] >= b - 2 and row[1] > 4 * s - 1]
    high = TERMINAL.select_rows(output, high_indices)
    pivot_columns = TERMINAL.pivot_columns(high)
    pivot_rows = TERMINAL.pivot_columns(high.transpose())
    actual_sources = [source_labels[i] for i in pivot_columns]
    actual_rows = [rows[high_indices[i]] for i in pivot_rows]
    expected_sources = [(s * s - 1, s, s, 0),
                        (s * s, s, s, 0)]
    expected_rows = [(b - 1, 4 * s), (b - 1, 4 * s + 1)]
    assert actual_sources == expected_sources
    assert actual_rows == expected_rows
    block = fmpq_mat([
        [high[row, column] for column in pivot_columns]
        for row in pivot_rows
    ])
    expected = fmpq_mat([
        [fmpq(4, 3) - fmpq(2, 3 * s * (3 * s - 1)),
         fmpq(-1, 3 * s - 1)],
        [fmpq(-1, 3 * s), 0],
    ])
    assert block == expected
    assert block.det() == fmpq(-1, 3 * s * (3 * s - 1))
    return {
        "s": s,
        "sources": actual_sources,
        "rows": actual_rows,
        "matrix": [[str(block[i, j]) for j in range(2)] for i in range(2)],
        "determinant": str(block.det()),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4])
    args = parser.parse_args()
    for value in args.s:
        print(audit(value), flush=True)

