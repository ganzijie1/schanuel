#!/usr/bin/env python3
"""Exact modular audit of the complementary-kernel compression in Note 1920."""

import argparse
import importlib.util
from math import factorial
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "note1916", HERE / "check-note1916-leading-transversality.py"
)
NOTE1916 = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(NOTE1916)


def kernel_basis(matrix):
    ambient = matrix.ncols()
    raw, nullity = matrix.nullspace()
    return nmod_mat([[raw[row, column] for column in range(nullity)]
                     for row in range(ambient)], matrix.modulus()), nullity


def audit(scale, prime):
    n, b, q, length, rows = NOTE1916.packet(scale)
    modulus_rows = [[value % prime for value in row] for row in rows]
    u_matrix = nmod_mat(modulus_rows, prime)

    limit = length + b + n + q + 2
    facts = [1] * limit
    for index in range(1, limit):
        facts[index] = facts[index - 1] * index % prime
    h_matrix = nmod_mat([
        [facts[r + b + k] * facts[q]
         * pow(facts[r + b + k + q + 1], -1, prime) % prime
         for k in range(n)]
        for r in range(length + 1)
    ], prime)

    k_basis, k_nullity = kernel_basis(u_matrix)
    j_basis, j_nullity = kernel_basis(h_matrix.transpose())
    expected = length + 1 - n
    assert k_nullity == j_nullity == expected
    pairing = j_basis.transpose() * k_basis
    large_det = (u_matrix * h_matrix).det()
    small_det = pairing.det()
    assert (large_det != 0) == (small_det != 0)
    assert large_det != 0
    return {
        "scale": scale,
        "prime": prime,
        "large_size": n,
        "compressed_size": expected,
        "large_det": int(large_det),
        "compressed_det": int(small_det),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-scale", type=int, default=2)
    args = parser.parse_args()
    primes = (1000003, 1000033, 1000037)
    for scale in range(1, args.max_scale + 1):
        for prime in primes:
            print(audit(scale, prime))
    print("Note 1920 complementary-kernel pairing: PASS")


if __name__ == "__main__":
    main()
