#!/usr/bin/env python3
"""Check full coefficient-matrix rank for small degrees."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


def load_base():
    path = Path(__file__).with_name("analyze-missing-edge-greedy-allocation.py")
    spec = importlib.util.spec_from_file_location("greedy", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def check(base, degree: int, prime: int):
    cutoff = base.cutoff(degree)
    powers = base.phi_powers(2 * degree, cutoff, prime)
    columns = [column for fibre in base.columns_by_collision_fibre(degree).values()
               for column in fibre]
    rows = [(radial, exponent)
            for radial in range(cutoff)
            for exponent in range(2 * (degree + radial) + 1)]
    matrix = nmod_mat(
        [[base.coefficient(column, row, degree, powers, prime)
          for column in columns] for row in rows],
        prime,
    )
    return len(rows), len(columns), matrix.rank()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    base = load_base()
    for degree in args.degrees:
        rows, columns, rank = check(base, degree, args.prime)
        print(f"L={degree}: rows={rows}, columns={columns}, rank={rank}")
        assert rank == columns


if __name__ == "__main__":
    main()
