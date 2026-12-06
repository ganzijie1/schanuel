#!/usr/bin/env python3
"""Audit the short terminal recurrence of the interior v=1 spine module."""

from __future__ import annotations

import argparse
import importlib.util
from math import comb, prod
from pathlib import Path


HERE = Path(__file__).resolve().parent

COMP_SPEC = importlib.util.spec_from_file_location(
    "compressed", HERE / "check-slope-popov-compressed-attachment.py")
assert COMP_SPEC is not None and COMP_SPEC.loader is not None
COMP = importlib.util.module_from_spec(COMP_SPEC)
COMP_SPEC.loader.exec_module(COMP)

INSPECT_SPEC = importlib.util.spec_from_file_location(
    "inspect", HERE / "inspect-pade-attachment-relation.py")
assert INSPECT_SPEC is not None and INSPECT_SPEC.loader is not None
INSPECT = importlib.util.module_from_spec(INSPECT_SPEC)
INSPECT_SPEC.loader.exec_module(INSPECT)


def audit(s, prime):
    B, interior, _missing, labels, matrix = COMP.build(s, prime)
    width = 2 * s - 2
    length = s * (s + 1)
    packets = []
    for u in range(B):
        indices = [i for i, label in enumerate(labels)
                   if label[0] == "interior" and label[1] == u]
        packets.append(COMP.select_columns(matrix, indices, prime))

    prefix = packets[0]
    for u in range(1, length):
        prefix = INSPECT.VS.hstack(prefix, packets[u], prime)
    assert prefix.rank() == prefix.ncols() == width * length

    rows = INSPECT.pivot_rows(prefix)
    coordinates = (INSPECT.select_rows(prefix, rows, prime).inv()
                   * INSPECT.select_rows(packets[length], rows, prime))
    reports = []
    diagonal_reports = []
    for u in range(length):
        block = INSPECT.select_rows(
            coordinates, list(range(u * width, (u + 1) * width)), prime)
        if block.rank():
            support = [i for i in range(width)
                       if any(block[i, j] for j in range(width))]
            reports.append((u, block.rank(), support))
            ell = length - 1 - u
            pairs = s - 2 - ell
            values = []
            rising = prod(2 * s + 2 + k for k in range(ell))
            for pair in range(pairs):
                expected_value = ((2 * s + 1) * (-1) ** ell * rising
                                  * comb(pair + ell + 1, ell + 1))
                row = 2 * pair
                column = 2 * ell + 2 + row
                assert int(block[row, column]) == expected_value % prime
                assert int(block[row + 1, column + 1]) == expected_value % prime
                values.append(expected_value)
            diagonal_reports.append((u, values))

    expected = [
        (length - (s - 1) + j, 2 * j, list(range(2 * j)))
        for j in range(1, s - 1)
    ]
    assert reports == expected
    reduced, rank = packets[length].rref()
    pivots = [next(j for j in range(reduced.ncols()) if reduced[i, j])
              for i in range(rank)]
    assert rank == 2 * s - 4
    assert pivots == list(range(2, 2 * s - 2))
    return {"s": s, "length": length,
            "terminal_packet_rank": rank,
            "terminal_window": reports,
            "signed_pair_diagonals": diagonal_reports}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4, 5])
    parser.add_argument("--prime", type=int, default=1009)
    args = parser.parse_args()
    for value in args.s:
        print(audit(value, args.prime), flush=True)
