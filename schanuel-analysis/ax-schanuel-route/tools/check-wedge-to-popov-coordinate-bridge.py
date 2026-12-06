#!/usr/bin/env python3
"""Compare canonical-wedge coordinates with the actual Popov quotient."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


WEDGE = load("wedge", "check-interior-canonical-wedge-minor.py")
COMP = load("compressed", "check-slope-popov-compressed-attachment.py")
INSPECT = load("inspect", "inspect-pade-attachment-relation.py")


def rational_mod(value, prime):
    return int(value.p) * pow(int(value.q) % prime, -1, prime) % prime


def audit(s, prime):
    width, _last, _all_rows, wedge_rows, old_columns, current_columns = WEDGE.parameters(s)
    wedge_old = WEDGE.rational_matrix(s, wedge_rows, old_columns)
    wedge_current = WEDGE.rational_matrix(s, wedge_rows, current_columns)
    wedge_coordinates = wedge_old.inv() * wedge_current

    _B, _interior, _missing, labels, matrix = COMP.build(s, prime)
    K = s * (s + 1)
    packets = []
    for u in range(K + 1):
        indices = [i for i, label in enumerate(labels)
                   if label[0] == "interior" and label[1] == u]
        packets.append(COMP.select_columns(matrix, indices, prime))
    prefix = packets[0]
    for u in range(1, K):
        prefix = INSPECT.VS.hstack(prefix, packets[u], prime)
    rows = INSPECT.pivot_rows(prefix)
    actual_coordinates = (INSPECT.select_rows(prefix, rows, prime).inv()
                          * INSPECT.select_rows(packets[K], rows, prime))

    compared = 0
    nonterminal_actual = 0
    for u in range(K):
        actual_start = u * width
        j = K - u
        for a in range(width):
            for b in range(width):
                actual = int(actual_coordinates[actual_start + a, b])
                if 1 <= j <= s - 2:
                    wedge = rational_mod(
                        wedge_coordinates[(j - 1) * width + a, b], prime)
                    assert actual == wedge
                    compared += 1
                else:
                    assert actual == 0
                    nonterminal_actual += 1
    return {"s": s, "prime": prime,
            "matching_terminal_entries": compared,
            "zero_preterminal_entries": nonterminal_actual}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4])
    parser.add_argument("--prime", type=int, default=1009)
    args = parser.parse_args()
    for order in args.s:
        print(audit(order, args.prime), flush=True)
