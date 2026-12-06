#!/usr/bin/env python3
"""Exact comparison of the Stirling and folded-log FACE-1 Schur blocks."""

import argparse
import importlib.util
from fractions import Fraction
from math import factorial
from pathlib import Path

from sympy import Matrix


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "face1", HERE / "check-critical-face1-pade.py")
FACE1 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(FACE1)


def gauge_entry(p, k, u, v, sign):
    value = Fraction(0)
    if p == u and k >= v:
        value += Fraction((-1) ** (k - v), k - v + 1)
    if k == u - 1 and p >= v + 1:
        value += sign * Fraction((-1) ** (p - v - 1), p - v)
    return value


def schur_remainder(old_rows, current_rows, base, candidates, entry):
    def matrix(rows, columns):
        return Matrix([[entry(p, k, u, v) for u, v in columns]
                       for p, k in rows])

    old_base = matrix(old_rows, base)
    pivot_rows = old_base.T.rref()[1]
    square = old_base[list(pivot_rows), :]
    assert square.rows == square.cols == len(base)
    old_candidates = matrix(old_rows, candidates)
    coefficients = square.inv() * old_candidates[list(pivot_rows), :]
    assert old_base * coefficients == old_candidates
    return (matrix(current_rows, candidates)
            - matrix(current_rows, base) * coefficients)


def audit(s, L, sign):
    B, Q = 2 * L + 1, 2 * L + 1 + s
    a = (2 * s - L + 2) // 2
    u0 = s + 1 if sign == 1 else s
    v0 = B - u0
    assert a >= 0 and v0 >= 0
    candidates = [(u0, v0 + h) for h in range(a)]
    available = [(u, v) for u in range(B) for v in range(B)
                 if u + v < Q]
    base = [column for column in available if column < candidates[0]]
    old_rows = [(q - k, k) for q in range(Q) for k in range(q + 1)]
    current_rows = [(Q - k, k) for k in range(a)]
    stirling = FACE1.stirling2(Q)

    def ordinary_entry(p, k, u, v):
        q = p + k
        return Fraction(FACE1.entry(stirling, q, k, u, v, sign),
                        factorial(q))

    original = schur_remainder(
        old_rows, current_rows, base, candidates, ordinary_entry)
    gauged = schur_remainder(
        old_rows, current_rows, base, candidates,
        lambda p, k, u, v: gauge_entry(p, k, u, v, sign))
    assert original == gauged
    determinant = gauged.det() if a else 1
    assert determinant
    return {
        "s": s,
        "L": L,
        "sign": sign,
        "order": a,
        "determinant": str(determinant),
        "equal_exact_schur_matrices": True,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", type=int)
    parser.add_argument("degrees", nargs="+", type=int)
    args = parser.parse_args()
    for degree in args.degrees:
        for parity_sign in (1, -1):
            print(audit(args.s, degree, parity_sign), flush=True)
    print("PASS: exact Stirling and folded-Pade Schur matrices agree")
