#!/usr/bin/env python3
"""Recover the actual triangular jet subspace from source-image pivots."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SHELL = load("check-residual-kernel-shell-labels.py", "triangle_shell")


def normalized_boundary(matrix, s, level, lower_count, prime):
    """Normalize only boundary rows, using fast block multiplication."""
    B = s*s + 3*s + 1
    R = 2*(s+1)**2
    q = nmod_mat(B, B, prime)
    for u in range(B):
        for h in range(min(level, B-1-u)+1):
            q[u+h, u] = SHELL.BOUNDARY.source_stirling_multiplier(
                u, h, prime)
    inverse = q.inv()
    boundary_rows = matrix.nrows() - lower_count
    answer = nmod_mat(boundary_rows, B*R, prime)
    for kind in range(R):
        block = nmod_mat(boundary_rows, B, prime)
        for i in range(boundary_rows):
            for u in range(B):
                block[i, u] = matrix[lower_count+i, u*R+kind]
        block = block * inverse
        for i in range(boundary_rows):
            for u in range(B):
                answer[i, u*R+kind] = block[i, u]
    return answer


def signed(value, prime):
    value = int(value)
    return value if value <= prime//2 else value-prime


def old_formal_labels(s, n, boundary_labels):
    B = s*s + 3*s + 1
    J = B+s
    labels = [(J-j, n+2-j, "current" if j == 0 else "old")
              for j in range(n)]
    for b in range((n+1)//2):
        ell0 = max(0, (n-1+b-s+1)//2)
        q0, d0 = J-(n-1)-b, 2+b
        for ell in range(ell0, b+1):
            for r in range(ell+1):
                q, d = q0+2*ell+r, d0+2*ell+r
                label = (q, d, "current" if q == J else "old")
                if label in boundary_labels:
                    labels.append(label)
    return list(dict.fromkeys(labels))


def predicted_source_pivots(n, s=None):
    """Two-arm pivot recursion forced by the Taylor-parity filtration."""
    if s == 2 and n == 2:
        return [(1, 2, 0, 0), (1, 2, 2, 0), (1, 1, 0, 0)]
    pivots = [(1, a, 0, 0) for a in range((n+3)//2, 0, -1)]
    for v in range(1, n//2+1):
        pivots.append((1, 1, 0, v))
        if n >= 2*v+1:
            pivots.append((1, 0, 0, v))
    return pivots


def audit(s, n, prime):
    level = s-n
    raw = []
    row_labels = source_labels = None
    for m in (level, level+1):
        matrix, row_labels, source_labels = SHELL.page_data(s, m, prime)
        raw.append(matrix)
    B = s*s + 3*s + 1
    R = 2*(s+1)**2
    lower_count = B*R
    boundary_labels = row_labels[lower_count:]
    kernels = [SHELL.residual_boundary_kernel(a, lower_count, prime)
               for a in raw]
    shell = SHELL.quotient_basis(kernels[0], kernels[1], prime)
    boundary = [normalized_boundary(raw[i], s, level+i,
                                    lower_count, prime)
                for i in range(2)]
    difference = boundary[1] - boundary[0]
    source_image = shell * difference
    assert source_image.rank() == shell.nrows()

    # RREF of [source image | boundary relation] records the row operation
    # in the right block.  Source columns come first in the declared
    # (u,a,r,v) jet order.
    augmented = nmod_mat(shell.nrows(),
                         source_image.ncols()+shell.ncols(), prime)
    for i in range(shell.nrows()):
        for j in range(source_image.ncols()):
            augmented[i, j] = source_image[i, j]
        for j in range(shell.ncols()):
            augmented[i, source_image.ncols()+j] = shell[i, j]
    reduced, rank = augmented.rref()
    assert rank == shell.nrows()
    pivot_columns = []
    relation_rows = []
    for i in range(rank):
        pivot = next(j for j in range(source_image.ncols()) if reduced[i, j])
        pivot_columns.append(pivot)
        relation_rows.append([reduced[i, source_image.ncols()+j]
                              for j in range(shell.ncols())])
    pivot_labels = [source_labels[j] for j in pivot_columns]
    predicted_pivots = predicted_source_pivots(n, s)
    assert pivot_labels == predicted_pivots, (s, n, pivot_labels,
                                               predicted_pivots)
    # The actual Q/Z triangle is the first n source-jet pivots.  Starting at
    # n=4 this prefix crosses v=0 and contains its first v=1 jet.
    triangle_indices = list(range(n))
    half_indices = list(range(n, rank))
    assert len(half_indices) == (n+1)//2
    formal_labels = old_formal_labels(s, n, boundary_labels)
    boundary_pivots = SHELL.pivot_columns(shell)
    missing_formal_pivots = [boundary_labels[j] for j in boundary_pivots
                             if boundary_labels[j] not in formal_labels]

    def relation_report(i):
        support = [(boundary_labels[j], signed(relation_rows[i][j], prime))
                   for j in range(len(boundary_labels)) if relation_rows[i][j]]
        first = support[0][0] if support else None
        return {"source_pivot": pivot_labels[i], "boundary_first": first,
                "boundary_support": support}

    return {
        "s": s, "n": n, "level": level, "prime": prime,
        "shell_dimension": shell.nrows(),
        "source_pivots": pivot_labels,
        "predicted_source_pivots": predicted_pivots,
        "pivot_recursion_matches": True,
        "v0_pivot_count": sum(label[3] == 0 for label in pivot_labels),
        "triangle_dimension": len(triangle_indices),
        "half_dimension": len(half_indices),
        "first_positive_v_triangle_pivot": next(
            (pivot_labels[i] for i in triangle_indices
             if pivot_labels[i][3] > 0), None),
        "old_formal_union_missing_boundary_pivots": missing_formal_pivots,
        "triangle_rows": [relation_report(i) for i in triangle_indices],
        "half_rows": [relation_report(i) for i in half_indices],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pairs", nargs="*", default=["4:3", "4:4", "5:5"])
    parser.add_argument("--primes", nargs="+", type=int,
                        default=[1_000_003, 1_000_033])
    args = parser.parse_args()
    for pair in args.pairs:
        s, n = map(int, pair.split(":"))
        for prime in args.primes:
            print(audit(s, n, prime), flush=True)
    print("PASS: actual triangle recovered from the source v-jet filtration")
