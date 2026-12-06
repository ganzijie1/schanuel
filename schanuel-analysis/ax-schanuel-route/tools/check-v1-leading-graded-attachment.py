#!/usr/bin/env python3
"""Compare the v=1 attachment with its leading Hermite-level graded model."""

from __future__ import annotations

import argparse
import importlib.util
from math import comb
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "vs", HERE / "check-vs-local-beta-modp.py")
assert SPEC is not None and SPEC.loader is not None
VS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VS)


def rational_factor(a, r, d, k, ell, prime):
    """Coefficient with a fixed Hermite exponent ell."""
    answer = 0
    for i in range(r + 1):
        first = comb(r, i) * pow(2, r - i, prime)
        j = k - r - i - ell
        if j < 0:
            continue
        if a == 0:
            second = 1 if j == 0 else 0
        else:
            second = ((-1) ** j * comb(a + j - 1, j)) % prime
        if a + r + i + j + 2 * ell == d:
            answer = (answer + first * second) % prime
    return answer


def audit(s, prime):
    B, chart, labels, rows, exact = VS.MODP.modular_matrix(s, prime)
    v0 = [i for i, label in enumerate(labels) if label[3] == 0]
    interior = [i for i, label in enumerate(labels)
                if label[3] == 1 and label[2] == 0
                and label[1] <= 2 * s - 3]
    missing_types = {
        label
        for m in range(1, s + 1)
        for label in ((2 * s - m, m - 1, 1),
                      (2 * s - m - 1, m - 1, 1))
    }
    missing = [i for i, label in enumerate(labels)
               if label[1:] in missing_types]
    selected = v0 + interior + missing
    graded = nmod_mat(len(rows), len(selected), prime)
    for new_j, old_j in enumerate(selected):
        u, a, r, v = labels[old_j]
        for i, (q, d) in enumerate(rows):
            k = q - u
            if k < 0:
                continue
            if v == 0:
                graded[i, new_j] = exact[i, old_j]
            else:
                graded[i, new_j] = rational_factor(
                    a, r, d, k, 1, prime)

    base_count = len(v0) + len(interior)
    exact_selected = VS.select_cols(exact, selected, prime)
    exact_base = VS.select_cols(exact_selected, list(range(base_count)), prime)
    graded_base = VS.select_cols(graded, list(range(base_count)), prime)
    exact_base_rank = exact_base.rank()
    graded_base_rank = graded_base.rank()
    missing_labels = [labels[i] for i in missing]
    reports = []
    for U in range(B):
        local = [base_count + j for j, label in enumerate(missing_labels)
                 if label[0] <= U]
        exact_rank = VS.select_cols(
            exact_selected, list(range(base_count)) + local, prime).rank()
        graded_rank = VS.select_cols(
            graded, list(range(base_count)) + local, prime).rank()
        reports.append((U, exact_rank - exact_base_rank,
                        graded_rank - graded_base_rank))
    return {
        "s": s,
        "exact_base_rank": exact_base_rank,
        "graded_base_rank": graded_base_rank,
        "profiles_equal": all(a == b for _u, a, b in reports),
        "first_differences": [(u, a, b) for u, a, b in reports if a != b][:8],
        "exact_profile": [a for _u, a, _b in reports],
        "graded_profile": [b for _u, _a, b in reports],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3])
    parser.add_argument("--prime", type=int, default=1009)
    args = parser.parse_args()
    for value in args.s:
        print(audit(value, args.prime), flush=True)
