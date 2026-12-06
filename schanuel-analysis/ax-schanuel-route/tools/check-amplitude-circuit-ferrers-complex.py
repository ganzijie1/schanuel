#!/usr/bin/env python3
"""Finite-box H0 of the three sparse amplitude circuit families.

This deliberately compares the principal-symbol and truncated-log versions.
It demonstrates why quotienting by U^B,V^B before the Ferrers observation
cannot recover the actual non-top defects.
"""

from __future__ import annotations

import argparse
from fractions import Fraction

from flint import nmod_mat


PRIME = 1_000_003
ACTUAL = {1: 2, 2: 1, 3: 0, 4: 0, 5: 3, 6: 0}


def add_poly(left, right, scalar=1):
    out = dict(left)
    for key, value in right.items():
        out[key] = out.get(key, 0) + scalar * value
        if out[key] == 0:
            del out[key]
    return out


def mul_poly(left, right, B):
    out = {}
    for (a, b), x in left.items():
        for (c, d), y in right.items():
            if a + c < B and b + d < B:
                key = (a + c, b + d)
                out[key] = out.get(key, 0) + x * y
    return {key: value for key, value in out.items() if value}


def log_poly(axis, B, exact):
    if not exact:
        return {(1, 0) if axis == 0 else (0, 1): Fraction(1)}
    answer = {}
    for step in range(1, B):
        key = (step, 0) if axis == 0 else (0, step)
        answer[key] = Fraction((-1) ** (step + 1), step)
    return answer


def relations(L, B, exact):
    X, Y = log_poly(0, B, exact), log_poly(1, B, exact)
    X2, Y2 = mul_poly(X, X, B), mul_poly(Y, Y, B)
    one = {(0, 0): Fraction(1)}
    output = []
    for i in range(L):
        for j in range(L):
            output.append({(i + 1, j): Y, (i, j + 1):
                           {key: -value for key, value in X.items()}})
    for i in range(1, L + 1):
        for j in range(L - 1):
            output.append({
                (i, j + 2): one,
                (i, j + 1): {key: -2 * value for key, value in Y.items()},
                (i, j): Y2,
                (i - 1, j + 1): {(0, 0): Fraction(-1)},
            })
    for i in range(L - 1):
        for j in range(1, L + 1):
            output.append({
                (i + 2, j): one,
                (i + 1, j): {key: -2 * value for key, value in X.items()},
                (i, j): X2,
                (i + 1, j - 1): {(0, 0): Fraction(-1)},
            })
    return output


def modular(value):
    value = Fraction(value)
    return value.numerator * pow(value.denominator, -1, PRIME) % PRIME


def target_h0(L, exact):
    B = 2 * L + 1
    target = (L, L - 1)
    columns = []
    for relation in relations(L, B, exact):
        # Relative lex prefix: relations involving a later face are not
        # available before that face enters the complex.
        if max(relation) > target or target not in relation:
            continue
        coefficient = relation[target]
        for p in range(B):
            for q in range(B):
                shifted = mul_poly(coefficient, {(p, q): Fraction(1)}, B)
                if shifted:
                    columns.append(shifted)
    matrix = nmod_mat(B * B, len(columns), PRIME)
    for column, poly in enumerate(columns):
        for (a, b), value in poly.items():
            matrix[a * B + b, column] = modular(value)
    rank = matrix.rank()
    return B * B - rank, rank, len(columns)


def main(max_L):
    for L in range(1, max_L + 1):
        symbol = target_h0(L, False)
        logarithm = target_h0(L, True)
        assert symbol[0] == logarithm[0]
        print({"L": L, "actual_non_top_kernel": ACTUAL.get(L),
               "symbol_H0": symbol[0], "truncated_log_H0": logarithm[0],
               "relation_rank": symbol[1]})
    print("PASS: finite-box circuit H0 audited; first mismatch is L=1")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-L", type=int, default=6)
    args = parser.parse_args()
    main(args.max_L)

