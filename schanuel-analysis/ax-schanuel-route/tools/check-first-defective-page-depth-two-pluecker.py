#!/usr/bin/env python3
"""Produce finite depth-(2,3) Pluecker certificates for the first defect.

The selected columns are discovered by a lexicographic rank scan, but rank
discovery is not used as a theorem: after selection we verify an explicit
square minor and the four adjugate identities.  Nonvanishing modulo either
prime proves that the corresponding integer minor is nonzero.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
from collections import Counter
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COUPLED = load("check-coupled-newton-shell-elimination.py", "depth2_coupled")
NEWTON = COUPLED.NEWTON


def upper_depth(L: int, column):
    i, j, _u, v = column
    return L - (i - j) + min(i, j) + 2 * v


def lower_depth(L: int, column):
    i, j, u, _v = column
    return L + (i - j) + min(i, j) + 2 * u


def pivot_columns(reduced, rank: int):
    pivots = []
    previous = -1
    for row in range(rank):
        pivot = next(
            column for column in range(previous + 1, reduced.ncols())
            if reduced[row, column]
        )
        pivots.append(pivot)
        previous = pivot
    return pivots


def build(L: int, prime: int):
    _Q, labels, columns = COUPLED.data(L)
    B = 2 * L + 1
    old_rows = [(q, n) for q, n in labels if q <= B]
    endpoint_rows = [
        (B + 1, -3 * L), (B + 1, -3 * L + 1),
        (B + 1, 3 * L - 1), (B + 1, 3 * L),
    ]
    old_columns = [column for column in columns
                   if COUPLED.valuation(column) <= B]
    rows = old_rows + endpoint_rows
    stirling = NEWTON.stirling2_table(B + 1)
    matrix = nmod_mat(len(rows), len(old_columns), prime)
    for row, (q, n) in enumerate(rows):
        for col, column in enumerate(old_columns):
            value = NEWTON.scaled_entry(q, n, column, stirling)
            if value:
                matrix[row, col] = value % prime
    return B, old_rows, endpoint_rows, old_columns, matrix


def certificate(L: int, prime: int, prescribed=None):
    B, old_rows, endpoints, columns, matrix = build(L, prime)
    size = len(old_rows) + 4
    if prescribed is None:
        reduced, rank = matrix.rref()
        assert rank == size
        selected = pivot_columns(reduced, rank)
    else:
        selected = prescribed
    assert len(selected) == size

    minor = nmod_mat(size, size, prime)
    for row in range(size):
        for col, source in enumerate(selected):
            minor[row, col] = matrix[row, source]
    determinant = int(minor.det())
    assert determinant
    inverse = minor.inv()

    supports = []
    depth_histograms = []
    for endpoint in range(4):
        inverse_column = len(old_rows) + endpoint
        vector = nmod_mat(size, 1, prime)
        for row in range(size):
            vector[row, 0] = inverse[row, inverse_column]
        image = minor * vector
        assert all(
            int(image[row, 0]) == (1 if row == inverse_column else 0)
            for row in range(size)
        )
        support = [selected[row] for row in range(size) if vector[row, 0]]
        supports.append(len(support))
        depth = lower_depth if endpoint < 2 else upper_depth
        histogram = Counter(depth(L, columns[source]) for source in support)
        depth_histograms.append(dict(sorted(histogram.items())))
        # This is the uniform edge obstruction of Note 1039 made visible on
        # the actual Pluecker representatives: the relevant outer two source
        # layers have zero coefficient.
        assert all(
            not vector[row, 0] or depth(L, columns[selected[row]]) >= 2
            for row in range(size)
        )

    fingerprint = hashlib.sha256(
        repr([columns[index] for index in selected]).encode("ascii")
    ).hexdigest()[:20]
    return {
        "L": L,
        "prime": prime,
        "old_rows": len(old_rows),
        "old_columns": len(columns),
        "selected": selected,
        "selected_fingerprint": fingerprint,
        "determinant_mod_p": determinant,
        "support_sizes": supports,
        "relevant_depth_histograms": depth_histograms,
        "page": B + 1,
        "endpoints": endpoints,
    }


def audit(L: int, primes):
    first = certificate(L, primes[0])
    selected = first.pop("selected")
    reports = [first]
    for prime in primes[1:]:
        report = certificate(L, prime, selected)
        report.pop("selected")
        assert report["selected_fingerprint"] == first["selected_fingerprint"]
        reports.append(report)
    return reports


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[2, 3, 4])
    parser.add_argument("--primes", nargs="*", type=int,
                        default=[1_000_003, 1_000_033])
    args = parser.parse_args()
    for degree in args.degrees:
        for result in audit(degree, args.primes):
            print(result, flush=True)
    print("PASS: four finite depth-(2,3) Pluecker endpoint certificates")
