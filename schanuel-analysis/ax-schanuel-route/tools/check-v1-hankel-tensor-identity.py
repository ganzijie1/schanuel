#!/usr/bin/env python3
"""Verify the exact (x,z) reciprocal-factorial tensor formula for v=0,1."""

from __future__ import annotations

import argparse
import importlib.util
from fractions import Fraction
from math import comb, factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "mixed", HERE / "check-d2-mixed-popov-signatures.py")
assert SPEC is not None and SPEC.loader is not None
MIXED = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MIXED)
COEFF = MIXED.COEFFICIENTS


def f_coefficient(a, r, degree):
    """Coefficient of z^degree in z^(a+r)(2+z)^r/(1+z)^a."""
    shifted = degree - a - r
    if shifted < 0:
        return Fraction(0)
    answer = Fraction(0)
    for i in range(r + 1):
        j = shifted - i
        if j < 0:
            continue
        first = comb(r, i) * 2 ** (r - i)
        if a == 0:
            second = 1 if j == 0 else 0
        else:
            second = (-1) ** j * comb(a + j - 1, j)
        answer += first * second
    return answer


def tensor_entry(u, a, r, v, q, d):
    lam = u - a
    alpha = d - q
    beta = 2 * q - d
    rational = f_coefficient(a, r, beta - 2 * lam)
    if v == 0:
        return rational if alpha == -lam else Fraction(0)
    assert v == 1
    level = alpha + lam
    return rational / factorial(level) if level >= 1 else Fraction(0)


def audit(s):
    B = s * s + 3 * s + 1
    checked = 0
    for a, r, v in MIXED.active_chart(s):
        if v > 1:
            continue
        for u in range(B):
            for q in range(B):
                for d in range(2, len(MIXED.active_chart(s)) + 2):
                    actual = Fraction(COEFF.coefficient((a, r, v), d, q - u))
                    expected = tensor_entry(u, a, r, v, q, d)
                    assert actual == expected, (s, u, a, r, v, q, d,
                                                actual, expected)
                    checked += 1
    return {"s": s, "entries_checked": checked}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[1, 2])
    args = parser.parse_args()
    for value in args.s:
        print(audit(value), flush=True)
