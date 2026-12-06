#!/usr/bin/env python3
"""Extract actual residual-kernel shell pivots, not merely their ranks."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "boundary_symbol", HERE/"check-general-stable-boundary-symbol.py")
assert SPEC is not None and SPEC.loader is not None
BOUNDARY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BOUNDARY)
PRIME = 1_000_003


def pivot_columns(matrix):
    reduced, rank = matrix.rref()
    pivots = []
    for i in range(rank):
        pivots.append(next(j for j in range(matrix.ncols())
                           if reduced[i, j]))
    return pivots


def page_data(s: int, level: int, prime: int = PRIME):
    D = 2*s+1
    R = 2*(s+1)**2
    B = s*s+3*s+1
    honest = tuple((a, r, v) for a in range(D+1) for r in range(a+1)
                   for v in range((D-a-r)//2+1))
    types = BOUNDARY.saturated_chart(s, honest)
    source_labels = [(u,)+kind for u in range(B) for kind in types]
    row_labels = ([(q, d, "lower") for q in range(B) for d in range(R)]
                  + [(q, d, "old") for q in range(B, B+s)
                     for d in range(2, R)]
                  + [(B+s, d, "current") for d in range(2, D+1)])

    rows = []
    for q, d, _layer in row_labels:
        values = [0]*(B*R)
        for u in range(max(0, q-B+1), min(B-1, q)+1):
            k = q-u
            off = u*R
            for j, kind in enumerate(types):
                value = 0
                for h in range(min(level, k)+1):
                    value += (BOUNDARY.source_stirling_multiplier(u, h, prime)
                              * BOUNDARY.coefficient(kind, d, k-h, prime))
                values[off+j] = value % prime
        rows.append(values)
    return nmod_mat(rows, prime), row_labels, source_labels


def first_support(vector, labels):
    support = [i for i in range(len(labels)) if vector[0, i]]
    if not support:
        return None, []
    return labels[support[0]], [labels[i] for i in support]


def normalize_source_basis(matrix, s: int, level: int, prime: int = PRIME):
    """Right-multiply by Q_level^-1 on each chart-type source chain."""
    R = 2*(s+1)**2
    B = s*s+3*s+1
    q = nmod_mat(B, B, prime)
    for u in range(B):
        for h in range(min(level, B-1-u)+1):
            q[u+h, u] = BOUNDARY.source_stirling_multiplier(u, h, prime)
    inverse = q.inv()
    normalized = nmod_mat(matrix.nrows(), matrix.ncols(), prime)
    for row in range(matrix.nrows()):
        for kind in range(R):
            for output_u in range(B):
                value = 0
                for input_u in range(B):
                    value += (matrix[row, input_u*R+kind]
                              * inverse[input_u, output_u])
                normalized[row, output_u*R+kind] = int(value)
    return normalized


def row_basis(matrix):
    reduced, rank = matrix.rref()
    return nmod_mat([[reduced[i, j] for j in range(matrix.ncols())]
                     for i in range(rank)], matrix.modulus())


def row_slice(matrix, start: int, stop: int):
    return nmod_mat([[matrix[i, j] for j in range(matrix.ncols())]
                     for i in range(start, stop)], matrix.modulus())


def residual_boundary_kernel(matrix, lower_count: int, prime: int = PRIME):
    """Relations among boundary rows modulo the common lower row space."""
    full, nullity = matrix.transpose().nullspace()
    boundary = matrix.nrows()-lower_count
    extracted = nmod_mat(nullity, boundary, prime)
    for j in range(nullity):
        for i in range(boundary):
            extracted[j, i] = full[lower_count+i, j]
    return row_basis(extracted)


def quotient_basis(big, small, prime: int = PRIME):
    """Canonical row basis of big/small, assuming small is contained in big."""
    stacked = nmod_mat(big.nrows()+small.nrows(), big.ncols(), prime)
    for i in range(big.nrows()):
        for j in range(big.ncols()):
            stacked[i, j] = big[i, j]
    for i in range(small.nrows()):
        for j in range(big.ncols()):
            stacked[big.nrows()+i, j] = small[i, j]
    assert stacked.rank() == big.rank()
    small_reduced = row_basis(small)
    small_pivots = pivot_columns(small_reduced)
    residual = nmod_mat(big.nrows(), big.ncols(), prime)
    for i in range(big.nrows()):
        for j in range(big.ncols()):
            residual[i, j] = big[i, j]
        for row, pivot in enumerate(small_pivots):
            value = int(residual[i, pivot])
            if value:
                for j in range(big.ncols()):
                    residual[i, j] -= value*small_reduced[row, j]
    return row_basis(residual)


def lift_boundary_relation(lower, boundary, relation, prime: int = PRIME):
    """Solve mu*lower = -relation*boundary with free variables set to zero."""
    target = relation*boundary
    equations = lower.ncols()
    unknowns = lower.nrows()
    augmented = nmod_mat(equations, unknowns+1, prime)
    for i in range(equations):
        for j in range(unknowns):
            augmented[i, j] = lower[j, i]
        augmented[i, unknowns] = -target[0, i]
    reduced, rank = augmented.rref()
    solution = nmod_mat(1, unknowns, prime)
    for i in range(rank):
        pivot = next(j for j in range(unknowns+1) if reduced[i, j])
        assert pivot < unknowns
        solution[0, pivot] = reduced[i, unknowns]
    assert solution*lower + target == nmod_mat(1, equations, prime)
    return solution


def audit(s: int, prime: int = PRIME):
    reports = []
    matrices = []
    row_labels = source_labels = None
    for level in range(s+1):
        matrix, row_labels, source_labels = page_data(s, level, prime)
        matrices.append(normalize_source_basis(matrix, s, level, prime))
    assert row_labels is not None and source_labels is not None
    lower_count = (s*s+3*s+1)*2*(s+1)**2
    kernels = [residual_boundary_kernel(matrix, lower_count, prime)
               for matrix in matrices]
    assert kernels[-1].nrows() == 0
    boundary_labels = row_labels[lower_count:]
    for level in range(s):
        current = matrices[level]
        nxt = matrices[level+1]
        shell = quotient_basis(kernels[level], kernels[level+1], prime)
        shell_rank = shell.nrows()
        n = s-level
        expected = (3*n+1)//2
        if s == 1 and level == 0:
            expected = 1
        assert shell_rank == expected, (s, level, shell_rank, expected)
        boundary_pivots = pivot_columns(shell)
        Q = s*s+3*s+1+s
        ferrers_labels = ([(Q-j, n+2-j, "current" if j == 0 else "old")
                           for j in range(n)]
                          + [(Q-(n-1)-j, 2+j,
                              "current" if n == 1 and j == 0 else "old")
                             for j in range((n+1)//2)])
        ferrers_indices = [boundary_labels.index(label)
                           for label in ferrers_labels]
        ferrers_minor = nmod_mat(shell_rank, len(ferrers_indices), prime)
        for i in range(shell_rank):
            for j, column in enumerate(ferrers_indices):
                ferrers_minor[i, j] = shell[i, column]
        ferrers_chart_rank = ferrers_minor.rank()
        if n <= 3 and not (s == 1 and level == 0):
            assert ferrers_chart_rank == shell_rank
            shell = ferrers_minor.inv()*shell
            boundary_pivots = ferrers_indices
        lower = row_slice(current, 0, lower_count)
        current_boundary = row_slice(current, lower_count, current.nrows())
        next_boundary = row_slice(nxt, lower_count, nxt.nrows())
        shell_image = nmod_mat(shell_rank, current.ncols(), prime)
        lifts = []
        for i in range(shell_rank):
            relation = nmod_mat([[shell[i, j]
                                  for j in range(shell.ncols())]], prime)
            mu = lift_boundary_relation(
                lower, current_boundary, relation, prime)
            image = mu*lower + relation*next_boundary
            for j in range(current.ncols()):
                shell_image[i, j] = image[0, j]
            first, support = first_support(relation, boundary_labels)
            lifts.append({"first_row": first, "support_size": len(support),
                          "support": support,
                          "support_coefficients": [
                              int(relation[0, boundary_labels.index(label)])
                              for label in support],
                          "q_range": ((min(x[0] for x in support),
                                       max(x[0] for x in support))
                                      if support else None),
                          "d_range": ((min(x[1] for x in support),
                                       max(x[1] for x in support))
                                      if support else None)})

        source_pivots = pivot_columns(shell_image)
        assert shell_image.rank() == shell_rank
        pivot_labels = [source_labels[j] for j in source_pivots]
        reports.append({
            "level": level,
            "distance": n,
            "shell_rank": shell_rank,
            "source_pivots": pivot_labels,
            "boundary_pivots": [boundary_labels[j]
                                for j in boundary_pivots],
            "ferrers_candidate_labels": ferrers_labels,
            "ferrers_coordinate_rank": ferrers_chart_rank,
            "pivot_v_values": [label[3] for label in pivot_labels],
            "pivot_labels_unique": len(set(pivot_labels)) == len(pivot_labels),
            "normalized_boundary_lifts": lifts,
        })
    return {"s": s, "prime": prime, "shells": reports}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3])
    args = parser.parse_args()
    for page in args.pages:
        print(audit(page), flush=True)
    print("PASS: actual residual-kernel shell images and labels extracted")
