#!/usr/bin/env python3
"""Exact modular audit of the leading Chebyshev--Jacobi transversality."""

import argparse
import importlib.util
from math import factorial
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "scan1912", HERE / "scan-catalan-e-pi-cleared-energy.py"
)
SCAN = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(SCAN)
CAUCHY = SCAN.CAUCHY


def packet(scale):
    n, g, h = 48 * scale, 4 * scale, 2 * scale
    length, c_parameter = 59 * scale, 63 * scale
    b, q = 7 * scale, 4 * scale
    p_rows, d_rows = CAUCHY.catalan_rows(
        n, g, h, c_parameter
    )
    max_degree = max(
        max(row.degree() for row in p_rows),
        max(row.degree() for row in d_rows if not row.is_zero),
    )
    facts = [factorial(j) for j in range(max_degree + length + 2)]
    ders = SCAN.derangements(max_degree + length + 2)

    rows = []
    d_max = n - 1 - g
    for degree in range(d_max + 1):
        row = p_rows[g + degree]
        rows.append([
            SCAN.endpoint_fast(row, m, True, facts, ders)
            for m in range(length + 1)
        ])
    for degree in range(1, g + 1):
        row = d_rows[g + degree]
        rows.append(
            [0] + [
                SCAN.endpoint_fast(row, m - 1, False, facts, ders)
                for m in range(1, length + 1)
            ]
        )
    assert len(rows) == n
    return n, b, q, length, rows


def audit(scale, primes):
    n, b, q, length, rows = packet(scale)
    outputs = []
    factorial_limit = length + b + n + q + 2
    for prime in primes:
        facts = [1] * factorial_limit
        for j in range(1, factorial_limit):
            facts[j] = facts[j - 1] * j % prime

        u_matrix = nmod_mat([
            [value % prime for value in row] for row in rows
        ], prime)
        h_rows = []
        for r in range(length + 1):
            h_rows.append([
                facts[r + b + k] * facts[q]
                * pow(facts[r + b + k + q + 1], -1, prime) % prime
                for k in range(n)
            ])
        h_matrix = nmod_mat(h_rows, prime)
        determinant = (u_matrix * h_matrix).det()
        outputs.append({
            "prime": prime,
            "rank_u": u_matrix.rank(),
            "determinant": int(determinant),
        })
        assert u_matrix.rank() == n
        assert determinant != 0
    return {
        "scale": scale,
        "shape_u": (n, length + 1),
        "outputs": outputs,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-scale", type=int, default=2)
    args = parser.parse_args()
    primes = (1000003, 1000033, 1000037)
    for scale in range(1, args.max_scale + 1):
        print(audit(scale, primes))
    print("Note 1916 leading transversality: PASS")


if __name__ == "__main__":
    main()
