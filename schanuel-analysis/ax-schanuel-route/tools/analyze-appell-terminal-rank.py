#!/usr/bin/env python3
"""Compute terminal ranks from the explicit exponential-Appell formula."""

from __future__ import annotations

import argparse
import importlib.util
import math
from pathlib import Path

from flint import nmod_mat


_PATH = Path(__file__).with_name("analyze-newton-staircase.py")
_SPEC = importlib.util.spec_from_file_location("newton_staircase", _PATH)
assert _SPEC is not None and _SPEC.loader is not None
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)


def rank(L: int, prime: int) -> int:
    rows, _data = _MODULE.selected_rows(L)
    columns = [
        (i, j, k, ell)
        for i in range(L + 1)
        for j in range(L + 1)
        for k in range(2 * L + 1)
        for ell in range(2 * L + 1)
    ]
    maximum = max(q for q, _n in rows)
    inverse_factorials = [
        pow(math.factorial(a), -1, prime) for a in range(maximum + 1)
    ]
    matrix = nmod_mat(len(rows), len(columns), prime)
    for column, (i, j, k, ell) in enumerate(columns):
        amplitude_degree = i + j
        amplitude_weight = i - j
        for row, (q, n) in enumerate(rows):
            value = 0
            for h in range(amplitude_degree + 1):
                a_num = q - h + n - amplitude_weight
                b_num = q - h - n + amplitude_weight
                if a_num % 2 or b_num % 2:
                    continue
                a, b = a_num // 2, b_num // 2
                if a < 0 or b < 0:
                    continue
                value += (
                    math.comb(amplitude_degree, h)
                    * pow(k, a, prime)
                    * pow(ell, b, prime)
                    * inverse_factorials[a]
                    * inverse_factorials[b]
                )
            if value % prime:
                matrix[row, column] = value % prime
    return matrix.rank()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for L in args.degrees:
        dimension = (L + 1) ** 2 * (2 * L + 1) ** 2
        print(
            f"L={L} rank={rank(L, args.prime)}/{dimension} prime={args.prime}",
            flush=True,
        )
