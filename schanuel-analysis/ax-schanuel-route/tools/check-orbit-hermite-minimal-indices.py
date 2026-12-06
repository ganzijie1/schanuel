#!/usr/bin/env python3
"""Finite-field audit of right minimal indices of the orbit-Hermite matrix.

This is evidence for Note 1667, not a characteristic-zero proof.  The script
also checks the Hilbert-function identity used to recover Forney indices.
"""

from collections import Counter
from fractions import Fraction
import argparse


def rank_mod(matrix, p):
    # Streaming sparse echelon form is much faster for the banded coefficient
    # systems than dense reduced row echelon form.
    basis = {}
    for dense_row in matrix:
        row = {j: x % p for j, x in enumerate(dense_row) if x % p}
        while row:
            pivot = min(row)
            if pivot not in basis:
                inv = pow(row[pivot], -1, p)
                basis[pivot] = {j: (inv * x) % p for j, x in row.items()}
                break
            c = row[pivot]
            for j, x in basis[pivot].items():
                value = (row.get(j, 0) - c * x) % p
                if value:
                    row[j] = value
                elif j in row:
                    del row[j]
    return len(basis)


def rank_q(matrix):
    basis = {}
    for dense_row in matrix:
        row = {j: Fraction(x) for j, x in enumerate(dense_row) if x}
        while row:
            pivot = min(row)
            if pivot not in basis:
                c = row[pivot]
                basis[pivot] = {j: x / c for j, x in row.items()}
                break
            c = row[pivot]
            for j, x in basis[pivot].items():
                value = row.get(j, 0) - c * x
                if value:
                    row[j] = value
                elif j in row:
                    del row[j]
    return len(basis)


def coefficient_slices(r, S, T, alpha, b, p):
    """Return A_k with A(Theta)=sum_k A_k Theta^k."""
    rows, cols = S * T, r * r
    delta = (r - 1) * (S - 1)
    out = [[[0] * cols for _ in range(rows)] for _ in range(delta + 1)]
    for n in range(S):
        for t in range(T):
            row = n * T + t
            for i in range(r):
                for j in range(r):
                    col = i * r + j
                    k = j * n
                    out[k][row][col] = (
                        pow((i + j * alpha) % p, t, p) * pow(b, i * n, p)
                    ) % p
    return out


def truncated_kernel_dimension(slices, d, p):
    """Dimension of polynomial vectors v of degree <=d satisfying A v=0."""
    delta, rows, cols = len(slices) - 1, len(slices[0]), len(slices[0][0])
    equations = rows * (d + delta + 1)
    unknowns = cols * (d + 1)
    mat = [[0] * unknowns for _ in range(equations)]
    for k, ak in enumerate(slices):
        for ell in range(d + 1):
            for u in range(rows):
                target = (k + ell) * rows + u
                base = ell * cols
                for v, value in enumerate(ak[u]):
                    mat[target][base + v] = value
    return unknowns - rank_mod(mat, p)


def coefficient_slices_q(r, S, T, alpha, b):
    rows, cols = S * T, r * r
    delta = (r - 1) * (S - 1)
    out = [[[Fraction(0)] * cols for _ in range(rows)] for _ in range(delta + 1)]
    for n in range(S):
        for t in range(T):
            row = n * T + t
            for i in range(r):
                for j in range(r):
                    out[j * n][row][i * r + j] = (i + j * alpha) ** t * b ** (i * n)
    return out


def truncated_kernel_dimension_q(slices, d):
    delta, rows, cols = len(slices) - 1, len(slices[0]), len(slices[0][0])
    mat = [[Fraction(0)] * (cols * (d + 1))
           for _ in range(rows * (d + delta + 1))]
    for k, ak in enumerate(slices):
        for ell in range(d + 1):
            for u in range(rows):
                for v, value in enumerate(ak[u]):
                    mat[(k + ell) * rows + u][ell * cols + v] = value
    return cols * (d + 1) - rank_q(mat)


def specialization_rank(r, S, T, alpha, b, theta, p):
    """Rank of A(theta), hence a lower bound for normal rank."""
    slices = coefficient_slices(r, S, T, alpha, b, p)
    rows, cols = S * T, r * r
    a = [[sum(pow(theta, k, p) * sl[u][v] for k, sl in enumerate(slices)) % p
          for v in range(cols)]
         for u in range(rows)]
    return rank_mod(a, p)


def recover_indices(hilbert, kernel_rank):
    """Recover indices from h(d)=sum_e max(0,d-e+1)."""
    first_diff = []
    prev = 0
    for h in hilbert:
        first_diff.append(h - prev)
        prev = h
    counts = []
    prev = 0
    for d, slope in enumerate(first_diff):
        counts.extend([d] * (slope - prev))
        prev = slope
    if prev != kernel_rank:
        return None
    return counts


def run_case(case):
    r, S, T, alpha, b, p, dmax, expected = case
    slices = coefficient_slices(r, S, T, alpha, b, p)
    normal_rank = max(specialization_rank(r, S, T, alpha, b, theta, p)
                      for theta in (1, 2, 5, 7))
    assert normal_rank == min(S * T, r * r), (case, normal_rank)
    kernel_rank = r * r - normal_rank
    hs = [truncated_kernel_dimension(slices, d, p) for d in range(dmax + 1)]
    indices = recover_indices(hs, kernel_rank)
    assert indices == expected, (case, hs, indices)
    assert all(hs[d] == sum(max(0, d - e + 1) for e in indices)
               for d in range(dmax + 1))
    return (r, S, T, tuple(indices), tuple(hs))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--extended", action="store_true",
                        help="also run the roughly one-minute r=6 audit")
    args = parser.parse_args()
    # p, alpha and b are deliberately varied.  The expected lists are fixed
    # regression data, obtained from the actual coefficient equations.
    cases = [
        (2, 1, 1, 2, 3, 101, 3, [0, 0, 0]),
        (3, 2, 2, 5, 7, 1009, 4, [0, 1, 1, 1, 1]),
        (3, 3, 2, 5, 7, 1009, 7, [3, 3, 4]),
        (4, 3, 3, 5, 7, 1009, 7, [3, 3, 3, 3, 3, 4, 4]),
        (4, 4, 3, 5, 7, 1009, 13, [9, 9, 10, 10]),
        (5, 4, 4, 5, 7, 1009, 12, [8, 8, 8, 8, 8, 8, 8, 8, 8]),
        (5, 5, 4, 5, 7, 1009, 26, [18, 18, 18, 23, 23]),
        (5, 3, 5, 5, 7, 1009, 9, [5, 5, 5, 5, 5, 5, 5, 5, 5, 5]),
        # A collision-prone specialization: it records that indices can drop.
        (4, 4, 3, 2, 3, 101, 12, [9, 9, 9, 9]),
    ]
    results = [run_case(c) for c in cases]
    assert Counter(results[0][3]) == Counter({0: 3})
    # Exact rational checks (alpha=2/7 avoids frequency collisions here).
    for r, S, T, expected in [
        (3, 2, 2, [0, 1, 1, 1, 1]),
        (3, 3, 2, [3, 3, 4]),
        (4, 4, 3, [9, 9, 10, 10]),
    ]:
        slices = coefficient_slices_q(r, S, T, Fraction(2, 7), Fraction(3))
        hs = [truncated_kernel_dimension_q(slices, d) for d in range(max(expected) + 3)]
        assert recover_indices(hs, r * r - S * T) == expected

    # Pure equation counting: if k(d+1)>R, a nonzero truncated kernel exists.
    for r, S, T, *_ in cases:
        k = r * r - S * T
        R = T * (r - 1) * S * (S - 1) // 2
        d = R // k
        assert k * (d + 1) > R
    print("orbit-Hermite minimal-index checks passed")
    for result in results:
        print(result)
    if args.extended:
        slices = coefficient_slices(6, 6, 5, 2, 3, 1009)
        tail = [truncated_kernel_dimension(slices, d, 1009) for d in (31, 32, 33)]
        assert tail == [0, 1, 7]
        print((6, 6, 5, (32, 33, 33, 33, 33, 33), tuple(tail)))


if __name__ == "__main__":
    main()
