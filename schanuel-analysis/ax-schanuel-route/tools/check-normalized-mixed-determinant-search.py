#!/usr/bin/env python3
"""Exact rational search for signs of normalized mixed Hermite minors.

All arithmetic is Fraction arithmetic.  Rational powers are made rational
by taking every node to be a common perfect Q-th power.
"""

from fractions import Fraction as F
from itertools import combinations


def binom(a, n):
    z = F(1)
    for k in range(n):
        z *= (a - k) / (k + 1)
    return z


def rational_power_perfect_q(base, p, q, common_q):
    assert common_q % q == 0
    return F(base) ** (p * (common_q // q))


def divided_difference(nodes, multiplicities, beta, roots, common_q):
    """Confluent divided difference [x_1^m1,...] X^beta."""
    z = []
    for x, m in zip(nodes, multiplicities):
        z.extend([x] * m)
    root_of = dict(zip(nodes, roots))
    table = []
    p, q = beta.numerator, beta.denominator
    for i, x in enumerate(z):
        # x=roots[node]^common_q, hence x^beta is exactly rational.
        root = root_of[x]
        table.append([rational_power_perfect_q(root, p, q, common_q)])
        for j in range(1, i + 1):
            if z[i] == z[i - j]:
                table[i].append(binom(beta, j) * table[i][0] / (x ** j))
            else:
                table[i].append(
                    (table[i][j - 1] - table[i - 1][j - 1])
                    / (z[i] - z[i - j])
                )
    return table[-1][-1]


def determinant(a):
    a = [row[:] for row in a]
    ans = F(1)
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return F(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            ans = -ans
        piv = a[j][j]
        ans *= piv
        for i in range(j + 1, len(a)):
            ratio = a[i][j] / piv
            for k in range(j + 1, len(a)):
                a[i][k] -= ratio * a[j][k]
    return ans


def normalized_minor(roots, common_q, T, betas):
    S = len(roots)
    N = S * T
    nodes = [F(r) ** common_q for r in roots]
    matrix = []
    for n in range(S):
        mult = [T] * S
        mult[n] += 1
        row = []
        for beta in betas:
            c = binom(beta, N)
            assert c
            row.append(divided_difference(nodes, mult, beta, roots, common_q) / c)
        matrix.append(row)
    return determinant(matrix)


def candidate_betas(common_q, N):
    vals = set()
    # Several disconnected ranges are intentional: normalization is defined
    # away from 0,...,N-1, and mixed ranges are the likeliest sign stress test.
    for p in range(-3 * common_q, (N + 4) * common_q + 1):
        b = F(p, common_q)
        if b.denominator <= common_q and b not in range(N):
            vals.add(b)
    return sorted(vals)


def run_search():
    tested = 0
    failures = []
    families = [
        ((1, 2, 3), 2),       # non-geometric nodes 1,4,9
        ((1, 2, 4), 2),       # geometric nodes 1,4,16
        ((1, 2, 3), 3),       # non-geometric nodes 1,8,27
        ((1, 2, 4, 8), 2),    # geometric nodes 1,4,16,64
        ((1, 2, 3, 4), 2),    # non-geometric nodes 1,4,9,16
    ]
    for roots, common_q in families:
        S = len(roots)
        for T in range(1, 4):
            pool = candidate_betas(common_q, S * T)
            # Exhaust representative ordered tuples, emphasizing mixtures of
            # negative and >N-1 frequencies while keeping runtime reproducible.
            tuples = list(combinations(pool, S))
            if len(tuples) > 260:
                stride = max(1, len(tuples) // 220)
                tuples = tuples[::stride][:220]
                edge = [tuple(pool[:S]), tuple(pool[-S:])]
                tuples.extend(edge)
            for betas in tuples:
                d = normalized_minor(roots, common_q, T, betas)
                tested += 1
                if d <= 0:
                    failures.append((roots, common_q, T, betas, d))
                    return tested, failures
    return tested, failures


def main():
    # Two hand-checkable exact certificates, one geometric and one not.
    d3 = normalized_minor((1, 2, 4), 2, 2,
                          (F(-3, 2), F(13, 2), F(15, 2)))
    d4 = normalized_minor((1, 2, 3, 4), 2, 1,
                          (F(-3, 2), F(-1, 2), F(9, 2), F(11, 2)))
    assert d3 > 0 and d4 > 0
    tested, failures = run_search()
    assert not failures, failures[0] if failures else None
    print("exact normalized mixed-minor search: PASS")
    print("certificates:", d3, d4)
    print("ordered parameter tuples tested:", tested)


if __name__ == "__main__":
    main()
