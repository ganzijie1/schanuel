#!/usr/bin/env python3
"""Exact check of the rational-arm suspension identity."""

from __future__ import annotations

import argparse
import importlib.util
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "coefficients", HERE / "check-d2-finite-lower-packet-counterexample.py")
assert SPEC is not None and SPEC.loader is not None
COEFF = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(COEFF)


def c(a, r, k):
    # A v=0 column is supported on deficit d=a+k.
    return Fraction(COEFF.coefficient((a, r, 0), a + k, k))


def suspended_coefficient(a, r, k):
    # [z^(k+1)] (2z-z^2+z^3-...) F_(a,r).
    answer = 2 * c(a, r, k)
    for degree in range(2, k + 2):
        answer += (-1) ** (degree - 1) * c(a, r, k + 1 - degree)
    return answer


def audit(max_a, max_r, max_k):
    checked = 0
    for a in range(max_a + 1):
        for r in range(max_r + 1):
            for k in range(max_k + 1):
                left = c(a + 1, r + 1, k + 1)
                right = suspended_coefficient(a, r, k)
                assert left == right, (a, r, k, left, right)
                checked += 1
    return {
        "checked": checked,
        "max_a": max_a,
        "max_r": max_r,
        "max_k": max_k,
        "identity": "F_(a+1,r+1)=z(2+z)/(1+z) F_(a,r)",
        "leading_filtered_multiplier": 2,
        "two_column_determinant_multiplier": 4,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-a", type=int, default=10)
    parser.add_argument("--max-r", type=int, default=10)
    parser.add_argument("--max-k", type=int, default=20)
    args = parser.parse_args()
    print(audit(args.max_a, args.max_r, args.max_k))

