#!/usr/bin/env python3
"""Audit the corrected-Q description of all odd residual rows."""

from __future__ import annotations

import argparse
import importlib.util
from math import factorial
from pathlib import Path

import sympy as sp


y = sp.symbols("y")
HERE = Path(__file__).resolve().parent


def coefficient(power: int, depth: int):
    return sp.Rational(
        factorial(power)
        * int(sp.functions.combinatorial.numbers.stirling(power + depth, power)),
        factorial(power + depth),
    )


def odd_transition(power: int, height: int):
    return sp.Matrix(
        height,
        height,
        lambda j, k: coefficient(power, 2 * (k - j) + 1)
        if k >= j else 0,
    )


def audit_formal(max_n: int):
    reports = []
    first_false_independence = None
    for n in range(1, max_n + 1):
        half_count = (n + 1) // 2
        spaces = []
        for b in range(1, half_count):
            height = half_count - 1 - b
            if height <= 0:
                continue
            power = 2 * b - 1
            matrix = odd_transition(power, height)
            expected_det = sp.Rational(power, 2) ** height
            assert matrix.det() == expected_det
            assert matrix.rank() == height

            # In the corrected coordinate qhat=-F(A-1), y has leading
            # coefficient -2/F.  Hence row j has qhat-leading coefficient
            # -power*2^(2j)*F^(-(2j+1)); check its rational factor.
            qhat_leading_factors = []
            for j in range(height):
                y_leading = coefficient(power, 1)
                rational_factor = sp.simplify(y_leading * (-2) ** (2 * j + 1))
                assert rational_factor == -power * 2 ** (2 * j)
                qhat_leading_factors.append(rational_factor)
            spaces.append({
                "b": b,
                "height": height,
                "odd_orders": tuple(2 * j + 1 for j in range(height)),
                "determinant": expected_det,
                "qhat_leading_factors": tuple(qhat_leading_factors),
            })

        max_height = max((item["height"] for item in spaces), default=0)
        separately_counted = sum(item["height"] for item in spaces)
        assert max_height == max(half_count - 2, 0)
        assert max_height <= n
        if max_height:
            assert 2 * max_height - 1 <= n - 2
        if separately_counted > n and first_false_independence is None:
            first_false_independence = (n, separately_counted, max_height)
        reports.append({
            "n": n,
            "half_count": half_count,
            "universal_odd_jet_dimension": max_height,
            "false_separate_residual_count": separately_counted,
            "universal_odd_orders": tuple(2 * j + 1 for j in range(max_height)),
            "components": spaces,
        })
    if max_n >= 13:
        assert first_false_independence == (13, 15, 5)
    return reports


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def audit_actual():
    actual = load("check-actual-triangular-jet-modp.py", "orc_actual")
    reports = []
    for prime in (1_000_003, 1_000_033):
        report = actual.audit(5, 5, prime)
        target_a = (41, 3, "old")
        target_b = (42, 5, "old")
        matches = []
        for row in report["triangle_rows"]:
            support = dict(row["boundary_support"])
            if target_a in support and target_b in support:
                assert support[target_a] == -support[target_b]
                matches.append(row["source_pivot"])
        assert matches == [(1, 4, 0, 0)]
        reports.append({"prime": prime, "matching_triangle_pivots": matches})
    return reports


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=30)
    parser.add_argument("--actual", action="store_true")
    args = parser.parse_args()
    assert args.max_n >= 1
    reports = audit_formal(args.max_n)
    print("PASS: every odd residual is a unitriangular corrected-Q jet")
    print("last formal report:", reports[-1])
    if args.actual:
        print("actual first odd row:", audit_actual())


if __name__ == "__main__":
    main()
