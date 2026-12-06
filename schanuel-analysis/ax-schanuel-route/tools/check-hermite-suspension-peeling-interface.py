#!/usr/bin/env python3
"""Exact audit of the Hermite-suspension interface in ambient peeling.

This checks identities of rational coefficients, not only modular ranks.
"""

from __future__ import annotations

import argparse
import importlib.util
from fractions import Fraction
from math import factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "coefficients", HERE / "check-d2-finite-lower-packet-counterexample.py")
assert SPEC is not None and SPEC.loader is not None
COEFF = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(COEFF)


def active_chart(s: int):
    answer = []
    for v in range(s + 1):
        q = s - v
        n = 2 * q + 1
        answer.extend((a, 0, v) for a in range(n + 1))
        for r in range(1, q + 1):
            answer.extend(((n - r, r, v), (n - r - 1, r, v)))
    return tuple(c for c in answer if c not in ((0, 0, 0), (1, 0, 0)))


def suspension_identity(kind, deficit: int, radial_degree: int):
    """g_(a,r,v+1)=(exp(t*w^2)-1) g_(a,r,v), coefficientwise."""
    a, r, v = kind
    left = COEFF.coefficient((a, r, v + 1), deficit, radial_degree)
    right = sum(
        Fraction(1, factorial(j))
        * COEFF.coefficient((a, r, v), deficit - 2 * j,
                            radial_degree - j)
        for j in range(1, radial_degree + 1)
    )
    return left == right


def audit(s: int, max_radial_degree: int):
    assert s >= 1
    smaller = active_chart(s - 1)
    larger = active_chart(s)
    suspended = tuple((a, r, v + 1) for a, r, v in smaller)
    suspended_set = set(suspended)
    larger_set = set(larger)
    assert len(smaller) == len(set(smaller))
    assert len(larger) == len(larger_set)
    assert suspended_set <= larger_set

    complement = tuple(c for c in larger if c not in suspended_set)
    rational = tuple(c for c in larger if c[2] == 0)
    extra_spines = ((0, 0, 1), (1, 0, 1))
    assert set(complement) == set(rational) | set(extra_spines)
    assert len(rational) == 4 * s
    assert len(complement) == 4 * s + 2

    identity_count = 0
    max_deficit = 2 * (s + 1) ** 2 - 1
    for kind in smaller:
        for radial_degree in range(max_radial_degree + 1):
            for deficit in range(2, max_deficit + 1):
                assert suspension_identity(kind, deficit, radial_degree), (
                    s, kind, deficit, radial_degree)
                identity_count += 1

    b_large = s * s + 3 * s + 1
    b_small = (s - 1) ** 2 + 3 * (s - 1) + 1
    assert b_large - b_small == 2 * s + 2
    return {
        "s": s,
        "small_chart": len(smaller),
        "large_chart": len(larger),
        "suspended_columns": len(suspended),
        "complement_columns": len(complement),
        "rational_columns": len(rational),
        "extra_spines": extra_spines,
        "source_wall_shift": b_large - b_small,
        "coefficient_identities": identity_count,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("orders", nargs="*", type=int, default=[1, 2, 3, 4, 5])
    parser.add_argument("--max-radial-degree", type=int, default=12)
    args = parser.parse_args()
    for order in args.orders:
        print(audit(order, args.max_radial_degree), flush=True)

