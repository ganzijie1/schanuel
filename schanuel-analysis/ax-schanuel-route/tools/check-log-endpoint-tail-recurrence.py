#!/usr/bin/env python3
"""Exact checks for the capped log(1+U) endpoint recurrence."""

from __future__ import annotations

import argparse
from math import comb

import sympy as sp


def falling(n: int, B: int) -> int:
    answer = 1
    for a in range(B):
        answer *= n - a
    return answer


def tail_matrix(B: int, k: int) -> sp.Matrix:
    return sp.Matrix([
        [sp.Rational((-1) ** (B + r - a + 1), B + r - a)
         for a in range(B)]
        for r in range(k)
    ])


def tail_value(coefficients: list[int], n: int) -> sp.Rational:
    return sum(sp.Rational((-1) ** (n - a + 1) * value, n - a)
               for a, value in enumerate(coefficients))


def audit(B: int) -> None:
    # Deterministic non-special source data exercise the scalar recurrence.
    coefficients = [(-1) ** a * (a * a + 3 * a + 1) for a in range(B)]
    values = {n: tail_value(coefficients, n)
              for n in range(B, 3 * B + 2)}
    for n in range(B, 2 * B + 2):
        recurrence = sum(comb(B, j) * falling(n + j, B) * values[n + j]
                         for j in range(B + 1))
        assert recurrence == 0, (B, n, recurrence)

    for k in range(1, B + 2):
        matrix = tail_matrix(B, k)
        assert matrix.rank() == min(B, k), (B, k, matrix.rank())

    # An automaton with width B-1 cannot represent all B first exits.
    assert tail_matrix(B, B).det() != 0
    print(f"B={B} recurrence_order={B} first_exit_rank={B}")


def main(max_B: int) -> None:
    for B in range(1, max_B + 1):
        audit(B)
    print("PASS over Q: exact log endpoint recurrence; generic width is B")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-B", type=int, default=15)
    args = parser.parse_args()
    main(args.max_B)

