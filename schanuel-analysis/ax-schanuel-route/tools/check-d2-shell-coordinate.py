#!/usr/bin/env python3
"""Audit the first torsion-root coordinate on actual relation shells."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ACTUAL = load("check-actual-triangular-jet-modp.py", "d2_actual")
SHELL = ACTUAL.SHELL


def coordinate_is_zero(matrix, column: int) -> bool:
    return all(not matrix[i, column] for i in range(matrix.nrows()))


def audit(s: int, n: int, prime: int):
    level = s - n
    matrices = []
    row_labels = None
    for m in (level, level + 1):
        matrix, row_labels, _source_labels = SHELL.page_data(s, m, prime)
        matrices.append(matrix)
    assert row_labels is not None
    B = s * s + 3 * s + 1
    R = 2 * (s + 1) ** 2
    lower_count = B * R
    boundary_labels = row_labels[lower_count:]
    coordinate = boundary_labels.index((B + level, 2, "old"))
    kernels = [SHELL.residual_boundary_kernel(matrix, lower_count, prime)
               for matrix in matrices]
    shell = SHELL.quotient_basis(kernels[0], kernels[1], prime)
    return {
        "s": s,
        "n": n,
        "level": level,
        "coordinate": boundary_labels[coordinate],
        "Km_coordinate_zero": coordinate_is_zero(kernels[0], coordinate),
        "Knext_coordinate_zero": coordinate_is_zero(kernels[1], coordinate),
        "shell_coordinate_zero": coordinate_is_zero(shell, coordinate),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pairs", nargs="*",
                        default=["1:1", "2:1", "2:2",
                                 "3:1", "3:2", "3:3",
                                 "4:3", "4:4"])
    parser.add_argument("--primes", nargs="+", type=int,
                        default=[1_000_003, 1_000_033])
    args = parser.parse_args()
    for pair in args.pairs:
        s, n = map(int, pair.split(":"))
        for prime in args.primes:
            report = audit(s, n, prime)
            assert report["Km_coordinate_zero"]
            assert report["Knext_coordinate_zero"]
            assert report["shell_coordinate_zero"]
            print(report, flush=True)
    print("PASS (finite audit only): the d=2 root coordinate vanishes")
