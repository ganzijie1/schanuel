#!/usr/bin/env python3
"""Explore adjacent-diagonal recurrences modulo the common Popov prefix.

This is a conjecture-discovery helper.  It compares reversible recurrences
over F_p with primitive integer relations for the canonical [0,p-1] lift.
"""

from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
from math import gcd
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location(
    "terminal_prefix_mixed", HERE / "check-mixed-frobenius-krylov-popov.py"
)
MIXED = module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MIXED)


def rank_mod(matrix, p):
    rows = [[int(x) % p for x in row] for row in matrix]
    rank = 0
    for column in range(len(rows[0]) if rows else 0):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][column], -1, p)
        rows[rank] = [(inverse * x) % p for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][column]:
                scalar = rows[i][column]
                rows[i] = [
                    (x - scalar * y) % p
                    for x, y in zip(rows[i], rows[rank])
                ]
        rank += 1
    return rank


def common_prefix(sequences):
    length = min(map(len, sequences))
    for i in range(length):
        if len({sequence[i] for sequence in sequences}) != 1:
            return sequences[0][:i]
    return sequences[0]


def primitive_relation(matrix):
    kernel = sp.Matrix(matrix).nullspace()
    if len(kernel) != 1:
        return None
    vector = kernel[0]
    denominator = 1
    for value in vector:
        denominator = sp.ilcm(denominator, int(sp.denom(value)))
    integers = [int(value * denominator) for value in vector]
    content = 0
    for value in integers:
        content = gcd(content, abs(value))
    return [value // content for value in integers]


def large_prime_factors(value, D):
    return sorted(q for q in sp.factorint(abs(value)) if q > D)


def degree_records(D):
    h = MIXED.BOCK.ceil_two_thirds(D) + 1
    T = MIXED.BOCK.analyzer.tau(D) - h
    primes = MIXED.BOCK.primes_between(D, T)
    data = {}
    patterns = []
    for p in primes:
        labels, rows, _forced = MIXED.newton_high_rows(D, p)
        leading, _reduced, _pivots = MIXED.shifted_popov(labels, rows, p)
        data[p] = (labels, rows, tuple(leading))
        patterns.append(tuple(leading))
    if not patterns:
        return []
    prefix = common_prefix(patterns)
    R = len(patterns[0])
    quotient_dimension = R - len(prefix)
    answer = []
    for p, (labels, rows, leading) in data.items():
        index = {label: j for j, label in enumerate(labels)}
        total = sum(leading[-1])
        diagonal = sorted(
            (label for label in labels if sum(label) == total),
            key=lambda label: -label[1],
        )
        if len(diagonal) < quotient_dimension + 1:
            continue
        columns = {
            label: [int(row[index[label]]) for row in rows]
            for label in prefix + tuple(diagonal)
        }
        B = [columns[label] for label in prefix]
        for start in range(len(diagonal) - quotient_dimension):
            window = diagonal[start:start + quotient_dimension + 1]
            full_columns = B + [columns[label] for label in window]
            matrix = list(map(list, zip(*full_columns)))
            if rank_mod(matrix, p) != R:
                continue
            relation = primitive_relation(matrix)
            if relation is None:
                continue
            tail = relation[-(quotient_dimension + 1):]
            reversible_mod_p = bool(tail[0] % p and tail[-1] % p)
            answer.append({
                "D": D, "p": p, "R": R, "prefix": len(prefix),
                "order": quotient_dimension, "total": total,
                "window": window, "tail": tail,
                "reversible_mod_p": reversible_mod_p,
                "left_large": large_prime_factors(tail[0], D),
                "right_large": large_prime_factors(tail[-1], D),
            })
    return answer


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-D", type=int, default=5)
    parser.add_argument("--max-D", type=int, default=20)
    args = parser.parse_args()
    for D in range(args.min_D, args.max_D + 1):
        records = degree_records(D)
        if not records:
            continue
        bad = [r for r in records if (not r["reversible_mod_p"])
               or r["left_large"] or r["right_large"]]
        print(f"D={D} windows={len(records)} bad={len(bad)}")
        if bad:
            print(bad[0])
