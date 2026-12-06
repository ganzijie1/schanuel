#!/usr/bin/env python3
"""Compare all actual Ferrers relations with the full Hermite left kernel.

This is an exploratory certificate for the next comparison theorem.  It
uses the original centered Stirling--Hermite matrix and independently
constructs every Ferrers relation G_(c,H) whose P-operator fits the cutoff.
"""

from __future__ import annotations

import importlib.util
import argparse
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load("analyze-logproduct-stirling-hilbert.py", "ferrers_full_matrix")
FERRERS = load("check-ferrers-weyl-edge-syzygies.py", "ferrers_relations")
BASE = FERRERS.BASE


def mod_fraction(value, prime):
    return value.numerator % prime * pow(value.denominator % prime, -1, prime) % prime


def candidates(L: int, cutoff: int):
    B = 2 * L + 1
    columns = []
    names = []
    # Once H is this large, both branches of mu exceed the terminal range
    # for every c<L.  The loose bound keeps the enumeration transparent.
    for c in range(L):
        for H in range(4 * L + 5):
            r = FERRERS.relation_power(c, H)
            shifts = cutoff - B * r
            if shifts <= 0:
                continue
            for q in range(shifts):
                lower = FERRERS.ferrers_relation(L, c, H, q)
                columns.extend((lower, BASE.reflect(lower)))
                names.extend(((c, H, q, "lower"), (c, H, q, "upper")))
    return columns, names


def check(L: int, cutoff: int, prime: int = 1_000_003):
    basis, labels, sparse_rows = ANALYZER.labeled_rows(L, cutoff, prime)
    label_index = {label: index for index, label in enumerate(labels)}
    actual_transpose = nmod_mat(len(basis), len(labels), prime)
    for row_index, row in enumerate(sparse_rows):
        for column, value in row.items():
            actual_transpose[column, row_index] = value

    columns, names = candidates(L, cutoff)
    relation_matrix = nmod_mat(len(labels), len(columns), prime)
    for column_index, relation in enumerate(columns):
        for label, value in relation.items():
            assert label in label_index, (L, cutoff, names[column_index], label)
            relation_matrix[label_index[label], column_index] = mod_fraction(value, prime)

    residue = actual_transpose * relation_matrix
    assert residue == nmod_mat(residue.nrows(), residue.ncols(), prime)
    full_nullity = len(labels) - actual_transpose.rank()
    ferrers_rank = relation_matrix.rank()
    return {
        "L": L,
        "T": cutoff,
        "full_nullity": full_nullity,
        "ferrers_columns": len(columns),
        "ferrers_rank": ferrers_rank,
        "deficit": full_nullity - ferrers_rank,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4, 5])
    parser.add_argument("--single", action="store_true", help="only use terminal-minus-one cutoff")
    args = parser.parse_args()
    for L in args.degrees:
        B = 2 * L + 1
        cutoffs = {(L + 1) * B - 1}
        if not args.single:
            cutoffs.add(min(4 * B, (L + 1) * B - 1))
        for T in sorted(cutoffs):
            print(check(L, T))
