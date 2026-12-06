#!/usr/bin/env python3
"""Verify A_v = H_v(J)L_v and locate the first within-block excess term."""

from __future__ import annotations

import argparse
import importlib.util
from fractions import Fraction
from math import factorial
from pathlib import Path

from sympy.functions.combinatorial.numbers import stirling


HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


BASE = load("overlap_minors", "check-d2-leading-overlap-minors.py")
MIXED = BASE.MIXED


def hermite(v: int, j: int) -> Fraction:
    if v == 0:
        return Fraction(1 if j == 0 else 0)
    return Fraction(factorial(v) * int(stirling(v + j, v, kind=2)),
                    factorial(v + j))


def audit(s: int):
    _B, _chart, labels, rows, exact = MIXED.exact_matrix(s)
    _B2, _chart2, _labels2, _rows2, leading = BASE.leading_matrix(s)
    row_index = {row: i for i, row in enumerate(rows)}
    for column, label in enumerate(labels):
        v = label[3]
        for i, (Q, d) in enumerate(rows):
            reconstructed = Fraction(0)
            for j in range(min(Q, (d - 2) // 2) + 1):
                earlier = row_index.get((Q - j, d - 2 * j))
                if earlier is not None:
                    reconstructed += hermite(v, j) * Fraction(
                        str(leading[earlier, column]))
            assert reconstructed == Fraction(str(exact[i, column])), (
                s, label, (Q, d), reconstructed, exact[i, column])
    print({"s": s, "identity": "A_v = H_v(J)L_v", "verified": True})


def within_pair_counterexample():
    s = 2
    _B, _chart, labels, rows, exact = MIXED.exact_matrix(s)
    _B2, _chart2, _labels2, _rows2, leading = BASE.leading_matrix(s)
    row_index = {row: i for i, row in enumerate(rows)}
    source_row = row_index[(7, 2)]
    target_row = row_index[(8, 4)]
    witness = None
    for column, label in enumerate(labels):
        if label[3] != 1 or not leading[source_row, column]:
            continue
        expected = hermite(1, 1) * Fraction(str(leading[source_row, column]))
        if Fraction(str(exact[target_row, column])) == expected and expected:
            witness = (label, str(leading[source_row, column]), str(expected))
            break
    assert witness is not None
    print({
        "minimal_within_radial_pair_block": {"s": 2, "v": 1, "E_k": 2},
        "leading_row": (7, 2),
        "positive_excess_row": (8, 4),
        "source_label": witness[0],
        "leading_coefficient": witness[1],
        "excess_one_coefficient": witness[2],
    })


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3])
    args = parser.parse_args()
    for page in args.pages:
        audit(page)
    within_pair_counterexample()
    print("PASS over Q: universal Hermite unipotent shear")
