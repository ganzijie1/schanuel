#!/usr/bin/env python3
"""Audit prefix ranks of the two-level chain residual modulo the Pade base."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "vs_beta", HERE / "check-vs-local-beta-modp.py")
assert SPEC is not None and SPEC.loader is not None
VS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VS)


def audit(s, prime):
    B, _chart, labels, rows, matrix = VS.MODP.modular_matrix(s, prime)
    D = 2 * s + 1
    index = {label: i for i, label in enumerate(labels)}
    v0 = [i for i, label in enumerate(labels) if label[3] == 0]
    interior_v1 = [i for i, label in enumerate(labels)
                   if label[3] == 1 and label[2] == 0
                   and label[1] <= 2 * s - 3]
    base = VS.select_cols(matrix, v0 + interior_v1, prime)
    base_rank = base.rank()

    residual = nmod_mat(matrix.nrows(), B * 2 * s, prime)
    column = 0
    for u in range(B):
        for m in range(1, s + 1):
            pairs = [
                ((u, D - m, m, 0), (u, D - m - 1, m - 1, 1)),
                ((u, D - 1 - m, m, 0),
                 (u, D - m - 2, m - 1, 1)),
            ]
            for level0, level1 in pairs:
                j0, j1 = index[level0], index[level1]
                for i in range(matrix.nrows()):
                    residual[i, column] = matrix[i, j0] - 2 * matrix[i, j1]
                column += 1

    residual_prefix = []
    quotient_prefix = []
    for u in range(B):
        prefix = VS.select_cols(residual, list(range((u + 1) * 2 * s)), prime)
        residual_prefix.append(prefix.rank())
        quotient_prefix.append(VS.hstack(base, prefix, prime).rank() - base_rank)

    residual_total = s * (s + 1) * (2 * s + 1)
    quotient_total = s * (2 * s * s - s + 3)
    expected_quotient = [min(2 * s * (u + 1), quotient_total)
                         for u in range(B)]
    assert residual_prefix[-1] == residual_total
    assert quotient_prefix == expected_quotient
    assert residual_total - quotient_total == 2 * s * (2 * s - 1)
    return {
        "s": s,
        "base_rank": base_rank,
        "residual_total": residual_total,
        "residual_tail_increments": [
            residual_prefix[u] - (residual_prefix[u - 1] if u else 0)
            for u in range(B)
            if u >= max(0, B - 2 * s - 2)
        ],
        "quotient_total": quotient_total,
        "absorbed_rank": residual_total - quotient_total,
        "absorbed_translation_packets": 2 * s - 1,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4])
    parser.add_argument("--prime", type=int, default=1000003)
    args = parser.parse_args()
    for s in args.s:
        print(audit(s, args.prime), flush=True)
