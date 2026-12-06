#!/usr/bin/env python3
"""Exact audit of Note 1977's endpoint-partition hypergeometric identity."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, prod


def rising(a, m):
    return prod(a + j for j in range(m))


def generalized_pochhammer(a, partition):
    return prod(rising(a - j, part) for j, part in enumerate(partition))


def hook_product(partition):
    answer = 1
    for i, row in enumerate(partition):
        for j in range(row):
            below = sum(other > j for other in partition[i + 1:])
            answer *= row - j + below
    return answer


def partitions_in_box(length, width):
    for entries in product(range(width + 1), repeat=length):
        if all(entries[j] >= entries[j + 1] for j in range(length - 1)):
            yield entries


def vandermonde(values):
    return prod(values[j] - values[i]
                for i in range(len(values)) for j in range(i + 1, len(values)))


def falling(a, m):
    return prod(a - j for j in range(m))


def direct_normalized(n, d, K, B):
    top = tuple(range(n - d + 1, n + 1))

    def unsigned_term(subset):
        return (vandermonde(subset) ** 2
                * prod(comb(n, k) ** 2 * falling(K, k) * (B - k)
                       for k in subset))

    top_term = unsigned_term(top)
    top_parity = (-1) ** sum(top)
    total = sum((-1) ** sum(subset) * unsigned_term(subset)
                for subset in combinations(range(n + 1), d))
    return Fraction(total, top_parity * top_term)


def partition_sum(n, d, K, B):
    b = B - n
    answer = Fraction(0)
    for partition in partitions_in_box(d, n - d + 1):
        size = sum(partition)
        hook = hook_product(partition)
        dpoch = generalized_pochhammer(d, partition)
        schur_at_one = Fraction(dpoch, hook)
        term = (Fraction((-1) ** size)
                * generalized_pochhammer(d - 1 - n, partition) ** 2
                * generalized_pochhammer(b + d, partition)
                * schur_at_one
                / generalized_pochhammer(d, partition)
                / generalized_pochhammer(b + d - 1, partition)
                / generalized_pochhammer(K - n + d, partition)
                / hook)
        answer += term
    return answer


def check_identity():
    for d in (2, 3, 4):
        for n in range(d, 8):
            for K, B in ((n + 3, n + 5), (3 * n + 2, 5 * n + 1)):
                assert direct_normalized(n, d, K, B) == partition_sum(n, d, K, B)


def check_target_dominance_boundary():
    # Exact absolute ratios on the first target cases.
    ratios = []
    single_neighbour = []
    d = 4
    for N in range(1, 7):
        n, K, B = 4 * N, 66 * N, 118 * N
        top = tuple(range(n - 3, n + 1))

        def unsigned_term(subset):
            return (vandermonde(subset) ** 2
                    * prod(comb(n, k) ** 2 * falling(K, k) * (B - k)
                           for k in subset))

        endpoint = unsigned_term(top)
        others = [unsigned_term(subset)
                  for subset in combinations(range(n + 1), d) if subset != top]
        ratios.append(Fraction(sum(others), endpoint))
        single_neighbour.append(max(others) > endpoint)
    assert all(ratio < 1 for ratio in ratios[:4])
    assert ratios[4] > 1
    assert not any(single_neighbour[:5])
    assert single_neighbour[5]


if __name__ == "__main__":
    check_identity()
    check_target_dominance_boundary()
    print("Note 1977 matrix-hypergeometric audit: PASS")
