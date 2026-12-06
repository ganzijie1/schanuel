#!/usr/bin/env python3
"""Express the JNB rank profile using only finite-window endpoint tails."""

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


ACTUAL = load("check-actual-triangular-jet-modp.py", "tail_jnb_actual")
SHELL = ACTUAL.SHELL
TAIL = load("check-finite-window-tail-factorization.py", "tail_jnb_tail")


def inverse_by_recurrence(B, level, prime):
    """Inverse of Q_level from its finite lower-Toeplitz recurrence."""
    answer = nmod_mat(B, B, prime)
    for u in range(B):
        answer[u, u] = 1
        for i in range(u+1, B):
            value = 0
            for h in range(1, min(level, i-u)+1):
                value += (SHELL.BOUNDARY.source_stirling_multiplier(
                    i-h, h, prime) * answer[i-h, u])
            answer[i, u] = -value
    identity = nmod_mat(B, B, prime)
    for i in range(B):
        identity[i, i] = 1
    assert TAIL.q_matrix(B, level, prime) * answer == identity
    return answer


def normalized_defect(s, level, row_labels, types, lower_count, prime):
    B = s*s + 3*s + 1
    R = 2*(s+1)**2
    labels = row_labels[lower_count:]
    inverse = inverse_by_recurrence(B, level, prime)
    endpoint = nmod_mat(len(labels), B*R, prime)
    commutator = nmod_mat(len(labels), B*R, prime)
    qmat = TAIL.q_matrix(B, level, prime)
    for row, (q, d, _layer) in enumerate(labels):
        cutoff = max(0, q-B+1)
        for kind_index, kind in enumerate(types):
            base = [TAIL.raw(kind, q, d, u, 0, prime) for u in range(B)]
            base_q = [sum(base[i]*qmat[i, j] for i in range(B))
                      for j in range(B)]
            masked_base_q = [base_q[j] if j >= cutoff else 0
                             for j in range(B)]
            masked_base = [base[i] if i >= cutoff else 0 for i in range(B)]
            masked_base_times_q = [
                sum(masked_base[i]*qmat[i, j] for i in range(B))
                for j in range(B)]
            comm = [int(masked_base_q[j]-masked_base_times_q[j]) % prime
                    for j in range(B)]
            for i in range(max(0, B-level), B):
                value = TAIL.tail(kind, q, d, i, level, B, prime)
                if i < cutoff:
                    value = 0
                if not value:
                    continue
                for u in range(i+1):
                    if inverse[i, u]:
                        endpoint[row, u*R+kind_index] += value*inverse[i, u]
            for i in range(B):
                if not comm[i]:
                    continue
                for u in range(i+1):
                    if inverse[i, u]:
                        commutator[row, u*R+kind_index] += comm[i]*inverse[i, u]
    return endpoint, commutator, endpoint+commutator


def pivot_columns(matrix):
    reduced, rank = matrix.rref()
    return [next(j for j in range(matrix.ncols()) if reduced[i, j])
            for i in range(rank)]


def product_rank(left, right):
    """Rank of a product, treating FLINT's 0x0 empty kernel as 0 x n."""
    if left.nrows() == 0:
        return 0
    return (left*right).rank()


def support_deficits(relations, boundary_labels):
    """Deficits occurring in the coordinate support of a relation space."""
    return sorted({boundary_labels[j][1]
                   for i in range(relations.nrows())
                   for j in range(relations.ncols())
                   if relations[i, j]})


def coordinate_strip_intersection(relations, boundary_labels, cutoff, prime):
    """Return K intersect {coordinates with d >= cutoff equal to zero}."""
    if relations.nrows() == 0:
        return relations
    high = [j for j, label in enumerate(boundary_labels)
            if label[1] >= cutoff]
    if not high:
        return relations
    restricted = nmod_mat(
        [[relations[i, j] for j in high]
         for i in range(relations.nrows())], prime)
    nullspace, nullity = restricted.transpose().nullspace()
    coefficients = nmod_mat(
        [[nullspace[i, j] for i in range(relations.nrows())]
         for j in range(nullity)], prime)
    if nullity == 0:
        return nmod_mat(0, relations.ncols(), prime)
    return SHELL.row_basis(coefficients*relations)


def projection_rank(relations, boundary_labels, predicate, prime):
    columns = [j for j, label in enumerate(boundary_labels)
               if predicate(label)]
    if relations.nrows() == 0 or not columns:
        return 0
    return nmod_mat([[relations[i, j] for j in columns]
                     for i in range(relations.nrows())], prime).rank()


def audit(s, n, prime):
    level = s-n
    raw = []
    row_labels = source_labels = None
    for m in (level, level+1):
        matrix, row_labels, source_labels = SHELL.page_data(s, m, prime)
        raw.append(matrix)
    B = s*s+3*s+1
    R = 2*(s+1)**2
    lower_count = B*R
    types = [label[1:] for label in source_labels[:R]]
    kernels = [SHELL.residual_boundary_kernel(a, lower_count, prime)
               for a in raw]
    shell = SHELL.quotient_basis(kernels[0], kernels[1], prime)

    defects = [normalized_defect(s, level+i, row_labels, types,
                                 lower_count, prime) for i in range(2)]
    endpoint_jump = defects[1][0]-defects[0][0]
    commutator_jump = defects[1][1]-defects[0][1]
    tail_jump = defects[1][2]-defects[0][2]
    direct = [ACTUAL.normalized_boundary(raw[i], s, level+i,
                                         lower_count, prime)
              for i in range(2)]
    direct_jump = direct[1]-direct[0]
    if tail_jump != direct_jump:
        mismatch = next((i, j, int(tail_jump[i, j]), int(direct_jump[i, j]))
                        for i in range(tail_jump.nrows())
                        for j in range(tail_jump.ncols())
                        if tail_jump[i, j] != direct_jump[i, j])
        raise AssertionError((s, n, level, mismatch))
    image = shell*tail_jump
    endpoint_image = shell*endpoint_jump
    commutator_image = shell*commutator_jump
    assert commutator_image.rank() == 0
    assert endpoint_image == image
    pivots = pivot_columns(image)
    labels = [source_labels[j] for j in pivots]
    predicted = ACTUAL.predicted_source_pivots(n, s)
    assert labels == predicted
    boundary_labels = row_labels[lower_count:]
    kernel_deficits = [support_deficits(kernel, boundary_labels)
                       for kernel in kernels]
    # A level-r commutator vanishes rowwise for d < B-r.  Therefore this
    # stronger common strip kills both level and level+1 commutators.
    common_zero_cutoff = B-(level+1)
    low_kernel = coordinate_strip_intersection(
        kernels[0], boundary_labels, common_zero_cutoff, prime)
    qrsb_stack = nmod_mat(kernels[1].nrows()+low_kernel.nrows(),
                          kernels[0].ncols(), prime)
    for i in range(kernels[1].nrows()):
        for j in range(kernels[0].ncols()):
            qrsb_stack[i, j] = kernels[1][i, j]
    for i in range(low_kernel.nrows()):
        for j in range(kernels[0].ncols()):
            qrsb_stack[kernels[1].nrows()+i, j] = low_kernel[i, j]
    qrsb_holds = qrsb_stack.rank() == kernels[0].rank()
    assert qrsb_holds
    high_projection_ranks = [projection_rank(
        kernel, boundary_labels,
        lambda label: label[1] >= common_zero_cutoff, prime)
        for kernel in kernels]
    assert high_projection_ranks[0] == high_projection_ranks[1]
    # q=B is commutator-free in every deficit, so the genuinely unsafe
    # block starts at the second old wall layer.
    unsafe_projection_ranks = [projection_rank(
        kernel, boundary_labels,
        lambda label: (label[0] > B and
                       label[1] >= common_zero_cutoff), prime)
        for kernel in kernels]
    assert unsafe_projection_ranks[0] == unsafe_projection_ranks[1]
    first = pivots[0]
    prefix_before_first = nmod_mat(
        [[image[i, j] for j in range(first)]
         for i in range(image.nrows())], prime)
    assert prefix_before_first.rank() == 0
    return {
        "s": s, "n": n, "level": level, "prime": prime,
        "tail_input_nodes": list(range(max(0, B-(level+1)), B)),
        "shell_dimension": shell.nrows(),
        "tail_rank": image.rank(),
        "endpoint_only_shell_rank": endpoint_image.rank(),
        "commutator_shell_rank": commutator_image.rank(),
        "Km_commutator_m_rank": product_rank(kernels[0], defects[0][1]),
        "Km_commutator_next_rank": product_rank(kernels[0], defects[1][1]),
        "Knext_commutator_m_rank": product_rank(kernels[1], defects[0][1]),
        "Knext_commutator_next_rank": product_rank(kernels[1], defects[1][1]),
        "Km_relation_deficits": kernel_deficits[0],
        "Knext_relation_deficits": kernel_deficits[1],
        "common_commutator_zero_cutoff": common_zero_cutoff,
        "Km_low_strip_dimension": low_kernel.nrows(),
        "QRSB_holds": qrsb_holds,
        "high_projection_ranks": high_projection_ranks,
        "unsafe_projection_ranks": unsafe_projection_ranks,
        "strong_RSB_holds": all(
            d < common_zero_cutoff for d in kernel_deficits[0]),
        "endpoint_only_equals_actual_jump": endpoint_jump == tail_jump,
        "prefix_rank_before_first_candidate": 0,
        "pivot_labels": labels,
        "small_page_exception": s == 2 and n == 2,
        "candidate_rank_jumps": [1]*len(labels),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pairs", nargs="*", default=["2:2", "3:3", "4:4"])
    parser.add_argument("--primes", nargs="+", type=int,
                        default=[1_000_003, 1_000_033])
    args = parser.parse_args()
    for pair in args.pairs:
        s, n = map(int, pair.split(":"))
        for prime in args.primes:
            print(audit(s, n, prime), flush=True)
    print("PASS: JNB rank profiles are reproduced by endpoint tails alone")
