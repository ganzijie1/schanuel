#!/usr/bin/env python3
"""Inspect the row operators conjugate to the two Hahn Casimirs."""

from __future__ import annotations

import argparse
import importlib.util
from collections import Counter
from pathlib import Path

from flint import nmod_mat


_PATH = Path(__file__).with_name("analyze-newton-staircase.py")
_SPEC = importlib.util.spec_from_file_location("newton_staircase", _PATH)
assert _SPEC is not None and _SPEC.loader is not None
_STAIRCASE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_STAIRCASE)


def diagonal(values, prime: int):
    matrix = nmod_mat(len(values), len(values), prime)
    for index, value in enumerate(values):
        matrix[index, index] = value
    return matrix


def support_profile(operator, rows):
    violations = []
    radial_offsets = Counter()
    angular_offsets = Counter()
    nonzero = 0
    for target in range(operator.nrows()):
        q_target, n_target = rows[target]
        for source in range(operator.ncols()):
            if not operator[target, source]:
                continue
            nonzero += 1
            q_source, n_source = rows[source]
            radial_offsets[q_target - q_source] += 1
            angular_offsets[n_target - n_source] += 1
            if q_source > q_target:
                violations.append((rows[target], rows[source]))
    return {
        "nonzero_entries": nonzero,
        "future_row_violations": len(violations),
        "first_violations": violations[:10],
        "radial_offsets": dict(sorted(radial_offsets.items())),
        "angular_offset_range": (
            min(angular_offsets, default=0),
            max(angular_offsets, default=0),
        ),
    }


def analyze(L: int, prime: int):
    rows, columns, matrix = _STAIRCASE.transformed_matrix(L, prime)
    inverse = matrix.inv()
    lambda_x = diagonal([k * (k + 1) for _e, _r, k, _ell in columns], prime)
    lambda_y = diagonal([ell * (ell + 1) for _e, _r, _k, ell in columns], prime)
    operator_x = matrix * lambda_x * inverse
    operator_y = matrix * lambda_y * inverse
    return {
        "degree": L,
        "size": len(rows),
        "prime": prime,
        "x": support_profile(operator_x, rows),
        "y": support_profile(operator_y, rows),
        "commutator_rank": (operator_x * operator_y - operator_y * operator_x).rank(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for degree in args.degrees:
        print(analyze(degree, args.prime), flush=True)
