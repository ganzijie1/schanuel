#!/usr/bin/env python3
"""Audit positivity and unipotence of the relative Hermite shear."""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import factorial


def multiply(left, right, degree):
    out = [Fraction(0) for _ in range(degree + 1)]
    for i, a in enumerate(left):
        for j, b in enumerate(right[:degree + 1 - i]):
            out[i + j] += a * b
    return out


def audit(max_power, degree):
    base = [Fraction(1, factorial(j + 1)) for j in range(degree + 1)]
    reports = []
    coefficients = [Fraction(1)] + [Fraction(0)] * degree
    for power in range(max_power + 1):
        assert coefficients[0] == 1
        # The zeroth power is the identity series: its off-diagonal
        # coefficients vanish.  Every positive power has strictly positive
        # coefficients in every audited degree.
        if power == 0:
            assert coefficients[1:] == [0] * degree
        else:
            assert all(value > 0 for value in coefficients)
        reports.append({"power": power,
                        "coefficients": [str(value) for value in coefficients]})
        coefficients = multiply(coefficients, base, degree)
    return {"max_power": max_power, "degree": degree,
            "all_constant_terms_one": True,
            "identity_power_nonnegative_and_positive_powers_strict": True,
            "reports": reports}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-power", type=int, default=8)
    parser.add_argument("--degree", type=int, default=12)
    args = parser.parse_args()
    print(audit(args.max_power, args.degree))
