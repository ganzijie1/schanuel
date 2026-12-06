#!/usr/bin/env python3
"""Verify the hidden (1,2,1) triangular jet on the n=4 shell."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "pcl", HERE / "check-pascal-component-modp.py")
assert SPEC is not None and SPEC.loader is not None
PCL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PCL)


def as_label_vector(row):
    return {(q, d): value for ((q, d, _layer), value) in row}


def audit(s: int, prime: int):
    report = PCL.audit(s, 4, prime)
    assert report["status"] == "base_ferrers_chart_deficient"
    diagonal = report["half_diagonal_reports"][1]
    rows = [as_label_vector(row) for row in diagonal["projection_rows"] if row]
    assert len(rows) == 2

    # Identify the endpoint-Pascal jet by its three consecutive terminal
    # coefficients (1,2,1).
    jet = next(row for row in rows if sorted(row.values()) == [1, 1, 2])
    other = next(row for row in rows if row is not jet)
    labels = sorted(set(jet) | set(other))
    combined = {label: (other.get(label, 0)-3*jet.get(label, 0)) % prime
                for label in labels}
    signed = {label: (value if value <= prime//2 else value-prime)
              for label, value in combined.items() if value % prime}

    J = s*s + 4*s + 1
    expected = {
        (J-4, 3): 1,
        (J-2, 5): -3,
        (J-1, 6): -2,
    }
    assert signed == expected, (s, prime, signed, expected)
    return {
        "s": s,
        "prime": prime,
        "pascal_jet": jet,
        "other_row": other,
        "other_minus_3_jet": signed,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[4, 5])
    parser.add_argument("--primes", nargs="+", type=int,
                        default=[1_000_003, 1_000_033])
    args = parser.parse_args()
    for page in args.pages:
        for prime in args.primes:
            print(audit(page, prime), flush=True)
    print("PASS: n=4 hidden triangle jet is (1,2,1), leaving (1,-3,-2)")
