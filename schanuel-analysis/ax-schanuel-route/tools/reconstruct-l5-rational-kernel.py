#!/usr/bin/env python3
"""Attempt CRT/rational reconstruction of the normalized L=5 kernel.

Reconstruction, even when stable across several primes, is evidence until
the resulting rational vectors are verified against the characteristic-zero
matrix.  This tool reports that distinction explicitly.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path

from sympy import ZZ
from sympy.polys.modulargcd import _integer_rational_reconstruction


HERE = Path(__file__).resolve().parent
CACHE = HERE / ".cache-l5-normalized-kernel"


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


BIRTH = load("analyze-first-amplitude-border-birth.py", "l5_reconstruct_birth")
TOWER = BIRTH.TOWER


def normalized_kernel(prime: int):
    cache_path = CACHE / f"{prime}.json"
    if cache_path.exists():
        payload = json.loads(cache_path.read_text(encoding="utf-8"))
        return [tuple(column) for column in payload["columns"]], payload["kernel"]

    L = 5
    B = 11
    _unused_B, _Q, _rows, _surplus = TOWER.STAIR.ledger(L)
    _basis, labels, _unused = TOWER.STAIR.BASE.central_matrix(L, prime)
    columns = [
        (i, j, a, b)
        for i in range(L + 1)
        for j in range(L + 1)
        if (i, j) != (L, L)
        for a in range(B)
        for b in range(B)
    ]
    matrix = TOWER.newton_matrix(labels, columns, prime)
    raw, nullity = matrix.nullspace()
    assert nullity == 3
    kernel = BIRTH.submatrix(
        raw, list(range(len(columns))), list(range(nullity)), prime
    )
    normalizers = [
        columns.index((5, 4, 10, 8)),
        columns.index((5, 4, 10, 9)),
        columns.index((5, 4, 10, 10)),
    ]
    corner = BIRTH.submatrix(kernel, normalizers, list(range(3)), prime)
    normalized = kernel * corner.inv()
    normalized_rows = [
        [int(normalized[row, column]) for column in range(3)]
        for row in range(len(columns))
    ]
    CACHE.mkdir(exist_ok=True)
    cache_path.write_text(
        json.dumps({"columns": columns, "kernel": normalized_rows}),
        encoding="utf-8",
    )
    return columns, normalized_rows


def combine_pair(a: int, p: int, b: int, q: int) -> int:
    return a + p * (((b - a) * pow(p, -1, q)) % q)


def audit(primes: list[int]):
    assert len(primes) >= 2
    columns, per_prime = normalized_kernel(primes[0])
    residues = per_prime
    modulus = primes[0]
    prefix_stability = []
    for prime in primes[1:]:
        other_columns, other = normalized_kernel(prime)
        assert other_columns == columns
        old_reconstructed = []
        if modulus > primes[0]:
            for row in residues:
                old_reconstructed.append([
                    _integer_rational_reconstruction(value, modulus, ZZ)
                    for value in row
                ])
            candidates = 0
            stable = 0
            zero_candidates = 0
            stable_zero = 0
            stable_nonzero = 0
            stable_nonzero_coordinates = []
            denominator_singular = 0
            for row_index, row in enumerate(old_reconstructed):
                for column_index, fraction in enumerate(row):
                    if fraction is None:
                        continue
                    candidates += 1
                    is_zero = int(fraction.numerator) == 0
                    if is_zero:
                        zero_candidates += 1
                    denominator = int(fraction.denominator) % prime
                    if denominator == 0:
                        denominator_singular += 1
                        continue
                    reduction = (
                        int(fraction.numerator) * pow(denominator, -1, prime)
                    ) % prime
                    if reduction == other[row_index][column_index]:
                        stable += 1
                        if is_zero:
                            stable_zero += 1
                        else:
                            stable_nonzero += 1
                            stable_nonzero_coordinates.append({
                                "column_label": columns[row_index],
                                "kernel_vector": column_index,
                                "fraction": str(fraction),
                            })
            prefix_stability.append({
                "old_prime_count": len(prefix_stability) + 2,
                "new_prime": prime,
                "candidates": candidates,
                "stable": stable,
                "zero_candidates": zero_candidates,
                "stable_zero": stable_zero,
                "stable_nonzero": stable_nonzero,
                "stable_nonzero_coordinates": stable_nonzero_coordinates,
                "denominator_singular": denominator_singular,
                "stable_fraction": stable / candidates if candidates else None,
            })
        residues = [
            [
                combine_pair(residues[row][column], modulus,
                             other[row][column], prime)
                for column in range(3)
            ]
            for row in range(len(columns))
        ]
        modulus *= prime

    reconstructed = []
    failures = 0
    maximum_numerator = 0
    maximum_denominator = 0
    for row in residues:
        out_row = []
        for value in row:
            fraction = _integer_rational_reconstruction(value, modulus, ZZ)
            if fraction is None:
                failures += 1
                out_row.append(None)
                continue
            maximum_numerator = max(maximum_numerator, abs(int(fraction.numerator)))
            maximum_denominator = max(maximum_denominator, int(fraction.denominator))
            out_row.append(fraction)
        reconstructed.append(out_row)

    return {
        "primes": primes,
        "modulus": modulus,
        "coordinates": len(columns) * 3,
        "reconstructed": len(columns) * 3 - failures,
        "failures": failures,
        "maximum_numerator": maximum_numerator,
        "maximum_denominator": maximum_denominator,
        "all_reconstructed": failures == 0,
        "prefix_stability": prefix_stability,
        "warning": "reconstruction is not a characteristic-zero kernel proof",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("primes", nargs="*", type=int,
                        default=[1_000_003, 1_000_033])
    args = parser.parse_args()
    print(audit(args.primes), flush=True)
