#!/usr/bin/env python3
"""Finite certificate for the first genuinely multilevel amplitude tower.

The column sets below are fixed before any elimination is performed.  RREF is
used only to measure their ranks; it is never used to choose the repaired
minor.
"""

from __future__ import annotations

import argparse
import importlib.util
from collections import Counter
from math import comb, factorial
from pathlib import Path

from flint import nmod_mat

HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


STAIR = load(
    "check-explicit-total-degree-central-staircase.py",
    "multilevel_tower_staircase",
)


def newton_matrix(labels, columns, prime: int):
    """Matrix for amplitude*(exp(X)-1)^a*(exp(Y)-1)^b.

    The last two coordinates of a column are Newton orders, not node
    coordinates.  The exponential generating coefficient is
    a! S(p,a)/p!, so no large facewise change-of-basis matrix is formed.
    """
    maximum = max(q for q, _n in labels)
    B = max(max(a, b) for _i, _j, a, b in columns) + 1
    stirling = [[0] * B for _ in range(maximum + 1)]
    stirling[0][0] = 1
    for degree in range(1, maximum + 1):
        for order in range(1, min(degree, B - 1) + 1):
            stirling[degree][order] = (
                stirling[degree - 1][order - 1]
                + order * stirling[degree - 1][order]
            ) % prime
    inverse_factorial = [
        pow(factorial(degree), -1, prime)
        for degree in range(maximum + 1)
    ]
    newton_coefficient = [
        [
            factorial(order) * stirling[degree][order]
            * inverse_factorial[degree] % prime
            for degree in range(maximum + 1)
        ]
        for order in range(B)
    ]
    matrix = nmod_mat(len(labels), len(columns), prime)
    for row, (q, n) in enumerate(labels):
        for column, (i, j, a, b) in enumerate(columns):
            value = 0
            for amplitude_power in range(min(i + j, q) + 1):
                remainder = q - amplitude_power
                numerator = remainder + n - i + j
                if numerator & 1:
                    continue
                p = numerator // 2
                s = remainder - p
                if p < a or s < b:
                    continue
                value += (
                    comb(i + j, amplitude_power)
                    * newton_coefficient[a][p]
                    * newton_coefficient[b][s]
                )
            matrix[row, column] = value % prime
    return matrix


def audit_l5(prime: int, basis: str):
    L = 5
    B, Q, G, surplus = STAIR.ledger(L)
    assert (B, Q, G, surplus) == (11, 64, 4240, 116)

    _basis, labels, _unused = STAIR.BASE.central_matrix(L, prime)
    non_top = [
        (i, j, u, v)
        for i in range(L + 1)
        for j in range(L + 1)
        if (i, j) != (L, L)
        for u in range(B)
        for v in range(B)
    ]
    top_prefix = [(L, L, u, v) for u in range(B) for v in range(B)][:8]
    removed_labels = {
        (5, 4, 10, 8),
        (5, 4, 10, 9),
        (5, 4, 10, 10),
    }
    repaired_non_top = [
        label for label in non_top if label not in removed_labels
    ]
    removed_suffix = [
        label for label in non_top if label in removed_labels
    ]
    assert len(repaired_non_top) == 4232
    assert len(removed_suffix) == 3

    # Put the proposed repaired basis first and the three rejected columns
    # last.  One RREF now proves all three advertised ranks.  If the first G
    # columns reduce to the identity, they are a basis.  If, in addition,
    # the last three coordinate columns vanish on the final eight basis
    # coordinates, every rejected column lies in the span of the 4232
    # retained non-top columns.
    repaired_basis = repaired_non_top + top_prefix
    assert len(repaired_basis) == G
    matrix_builder = STAIR.node_matrix if basis == "node" else newton_matrix
    augmented = matrix_builder(labels, repaired_basis + removed_suffix, prime)
    reduced, augmented_rank = augmented.rref()
    assert augmented_rank == G
    for diagonal in range(G):
        assert reduced[diagonal, diagonal] == 1
    for column in range(G, G + 3):
        for top_coordinate in range(G - 8, G):
            assert reduced[top_coordinate, column] == 0

    dependency_support = []
    for offset, rejected in enumerate(removed_suffix):
        column = G + offset
        support = [
            repaired_basis[row]
            for row in range(G)
            if reduced[row, column] != 0
        ]
        face_counts = Counter(label[:2] for label in support)
        if basis == "node":
            assert len(support) == 4103
            assert len(face_counts) == 35
        else:
            assert len(support) == 4015
            assert len(face_counts) == 35
        dependency_support.append({
            "rejected": rejected,
            "support_size": len(support),
            "support_faces": len(face_counts),
            "face_count_histogram": sorted(Counter(face_counts.values()).items()),
        })

    # The retained non-top columns are part of a basis, hence independent;
    # the rejected suffix lies in their span by the coordinate test above.
    non_top_rank = len(repaired_non_top)
    # The first five top columns are also distinct members of that basis.
    single_rank = non_top_rank + 5
    repaired_rank = G
    return {
        "L": L,
        "prime": prime,
        "basis": basis,
        "rows": G,
        "non_top_columns": len(non_top),
        "non_top_rank": non_top_rank,
        "single_top_prefix": 5,
        "single_tower_rank": single_rank,
        "removed_penultimate_suffix": sorted(removed_labels),
        "repaired_top_prefix": 8,
        "repaired_tower_rank": repaired_rank,
        "dependency_support": dependency_support,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, default=1_000_003)
    parser.add_argument("--basis", choices=["node", "newton"], default="node")
    args = parser.parse_args()
    print(audit_l5(args.prime, args.basis), flush=True)
    print("PASS (finite audit): L=5 has the stated modular two-level profile")
