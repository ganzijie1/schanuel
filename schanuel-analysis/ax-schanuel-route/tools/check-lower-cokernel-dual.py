#!/usr/bin/env python3
"""Audit the lower Toeplitz cokernel dual and its wall evaluations."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE/filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


BOUNDARY = load("check-general-stable-boundary-symbol.py", "lower_boundary")
SHELL = load("check-residual-kernel-shell-labels.py", "lower_shell")
PRIME = 1_000_003


def kernel_basis(matrix, prime=PRIME):
    full, nullity = matrix.nullspace()
    basis = nmod_mat(matrix.ncols(), nullity, prime)
    for i in range(matrix.ncols()):
        for j in range(nullity):
            basis[i, j] = full[i, j]
    return basis


def audit(s: int, prime: int = PRIME):
    matrix, row_labels, source_labels = SHELL.page_data(s, 0, prime)
    matrix = SHELL.normalize_source_basis(matrix, s, 0, prime)
    R = 2*(s+1)**2
    B = s*s+3*s+1
    lower_count = B*R
    lower = SHELL.row_slice(matrix, 0, lower_count)
    boundary = SHELL.row_slice(matrix, lower_count, matrix.nrows())

    # Independently rebuild the block Toeplitz matrix from G_dc(t).
    types = [source_labels[j][1:] for j in range(R)]
    toeplitz = nmod_mat(lower_count, lower_count, prime)
    for q in range(B):
        for d in range(R):
            row = q*R+d
            for u in range(q+1):
                for c, kind in enumerate(types):
                    toeplitz[row, u*R+c] = BOUNDARY.coefficient(
                        kind, d, q-u, prime)
    assert toeplitz == lower

    dual = kernel_basis(lower, prime)
    F = s*(s+1)*(3*s*s+8*s+7)//3
    assert dual.ncols() == F
    assert lower*dual == nmod_mat(lower_count, F, prime)

    wall_values = boundary*dual
    return {
        "s": s,
        "B": B,
        "R": R,
        "dual_dimension": dual.ncols(),
        "smith_defect": F,
        "all_lower_coefficients_vanish": True,
        "wall_evaluation_rank": wall_values.rank(),
        "boundary_rank_increment": matrix.rank()-lower.rank(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3])
    args = parser.parse_args()
    for page in args.pages:
        report = audit(page)
        assert report["wall_evaluation_rank"] == \
            report["boundary_rank_increment"]
        print(report, flush=True)
    print("PASS: the lower rectangle is the stated Toeplitz multiplication, "
          "and its kernel is the full dual detector of wall row classes")
