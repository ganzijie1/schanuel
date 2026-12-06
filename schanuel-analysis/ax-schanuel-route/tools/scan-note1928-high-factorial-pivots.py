#!/usr/bin/env python3
"""Scan pivot columns of the high endpoint packet in the scalar P basis."""

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "note1916", HERE / "check-note1916-leading-transversality.py"
)
NOTE1916 = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(NOTE1916)


def pivots(matrix):
    reduced, rank = matrix.rref()
    output = []
    for row in range(rank):
        output.append(next(column for column in range(matrix.ncols())
                           if reduced[row, column] != 0))
    return output


def audit(scale, prime):
    n, _, _, length, endpoint_rows = NOTE1916.packet(scale)
    alpha, pole_count = 7 * scale + 1, 52 * scale
    inverse_denominators = []
    for r in range(length + 1):
        denominator = 1
        for offset in range(pole_count):
            denominator = denominator * (r + alpha + offset) % prime
        inverse_denominators.append(pow(denominator, -1, prime))
    scalar_image = nmod_mat([
        [pow(r, degree, prime) * inverse_denominators[r] % prime
         for degree in range(n)]
        for r in range(length + 1)
    ], prime)
    endpoint = nmod_mat([[value % prime for value in row]
                         for row in endpoint_rows], prime)
    full = endpoint * scalar_image
    g = 4 * scale
    high = nmod_mat([[full[n - g + row, column] for column in range(n)]
                     for row in range(g)], prime)
    high_pivots = pivots(high)
    assert len(high_pivots) == g
    return {
        "scale": scale,
        "prime": prime,
        "high_pivots": high_pivots,
        "high_free_tail": list(range(n - g, n)),
        "full_det": int(full.det()),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-scale", type=int, default=2)
    args = parser.parse_args()
    for scale in range(1, args.max_scale + 1):
        for prime in (1000003, 1000033, 1000037):
            print(audit(scale, prime))
