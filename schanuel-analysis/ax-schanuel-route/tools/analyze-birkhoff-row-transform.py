"""Inspect the row transform from selected jets to rectangular Hermite monomials."""

from __future__ import annotations

import argparse
import importlib.util
from math import comb
from pathlib import Path

from flint import fmpq_mat


def load_module(filename: str, name: str):
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load_module("analyze-logproduct-anchor-base-locus.py", "anchor_base_locus")
MINOR = load_module("analyze-terminal-full-minor.py", "terminal_full_minor")


def selected_rows(degree, jets, labels):
    old = []
    for row, (order, exponent) in enumerate(labels):
        if order >= jets:
            continue
        left, right = MINOR.central_bounds(degree, order)
        if left <= exponent <= right:
            old.append(row)
    even_quota, odd_quota, trace_kernel = MINOR.parity_quotas(degree, jets, len(old))
    left, right = MINOR.central_bounds(degree, jets)
    base = left
    if trace_kernel > 0 and base % 2:
        base += 1
    elif trace_kernel < 0 and base % 2 == 0:
        base += 1
    exponents = set(
        [n for n in range(base, right + 1) if n % 2 == 0][:even_quota]
        + [n for n in range(base, right + 1) if n % 2 != 0][:odd_quota]
    )
    terminal = [
        row for row, label in enumerate(labels)
        if label[0] == jets and label[1] in exponents
    ]
    return old + terminal


def spectral_transform(basis):
    index = {entry: position for position, entry in enumerate(basis)}
    transform = fmpq_mat(len(basis), len(basis))
    for column, (i, j, first_node, second_node) in enumerate(basis):
        for first_power in range(first_node + 1):
            for second_power in range(second_node + 1):
                row = index[(i, j, first_power, second_power)]
                transform[row, column] = comb(first_node, first_power) * comb(second_node, second_power)
    return transform


def hermite_matrix(degree: int, basis):
    block = 2 * degree + 1
    size = (degree + 1) * block
    monomials = [(r, s) for r in range(size) for s in range(size)]
    rows = []
    for r, s in monomials:
        row = []
        for i, j, first_node, second_node in basis:
            if r < i or s < j:
                row.append(0)
            else:
                row.append(
                    comb(r, i)
                    * first_node ** (r - i)
                    * comb(s, j)
                    * second_node ** (s - j)
                )
        rows.append(row)
    return monomials, fmpq_mat(rows)


def analyze(degree: int, jets: int, show_rows: bool):
    basis, labels, full = ANALYZER.rational_matrix(degree, jets + 1)
    rows = selected_rows(degree, jets, labels)
    selected = fmpq_mat([
        [full[row, column] for column in range(full.ncols())]
        for row in rows
    ])
    selected_spectral = selected * spectral_transform(basis)
    monomials, hermite = hermite_matrix(degree, basis)
    assert hermite.det()
    transform = selected_spectral * hermite.inv()
    profiles = []
    for matrix_row, source_row in enumerate(rows):
        support = [
            monomials[column]
            for column in range(transform.ncols())
            if transform[matrix_row, column]
        ]
        total_degrees = [r + s for r, s in support]
        weights = [r - s for r, s in support]
        profiles.append({
            "label": labels[source_row],
            "support_size": len(support),
            "total_degree_range": (min(total_degrees), max(total_degrees)),
            "weight_range": (min(weights), max(weights)),
            **({"support": support} if show_rows else {}),
        })
    return {
        "degree": degree,
        "jets": jets,
        "dimension": len(basis),
        "row_transform_rank": transform.rank(),
        "row_transform_nonzero": bool(transform.det()),
        "profiles": profiles,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, required=True)
    parser.add_argument("--jets", type=int, required=True)
    parser.add_argument("--show-rows", action="store_true")
    args = parser.parse_args()
    for key, value in analyze(args.degree, args.jets, args.show_rows).items():
        print(f"{key}: {value}", flush=True)


if __name__ == "__main__":
    main()
