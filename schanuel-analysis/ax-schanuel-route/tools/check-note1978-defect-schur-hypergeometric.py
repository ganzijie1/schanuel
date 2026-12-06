#!/usr/bin/env python3
"""Exact checks for Note 1978's defect/Schur hypergeometric formula."""

from fractions import Fraction
from itertools import combinations
from math import comb, prod


def falling(value, order):
    return prod(value - j for j in range(order))


def rising(value, order):
    return prod(value + j for j in range(order))


def generalized_pochhammer(value, partition):
    return prod(rising(value - j, part)
                for j, part in enumerate(partition))


def schur_dimension(partition, d):
    numerator = 1
    denominator = 1
    for i in range(d):
        for j in range(i + 1, d):
            numerator *= partition[i] - partition[j] + j - i
            denominator *= j - i
    assert numerator % denominator == 0
    return numerator // denominator


def hook_product(partition):
    answer = 1
    for i, row in enumerate(partition):
        for column in range(row):
            below = sum(other > column for other in partition[i + 1:])
            answer *= row - column + below
    return answer


def partitions_in_rectangle(d, width, prefix=()):
    if len(prefix) == d:
        yield prefix
        return
    upper = width if not prefix else prefix[-1]
    for part in range(upper, -1, -1):
        yield from partitions_in_rectangle(d, width, prefix + (part,))


def vandermonde(values):
    return prod(values[j] - values[i]
                for i in range(len(values)) for j in range(i + 1, len(values)))


def particle_weight(n, K, B, k):
    return Fraction(((-1) ** k * comb(n, k) ** 2
                     * falling(K, k) * (B - k)), B)


def hankel_and_ground(n, K, B, d):
    total = Fraction(0)
    for nodes in combinations(range(n + 1), d):
        total += vandermonde(nodes) ** 2 * prod(
            particle_weight(n, K, B, k) for k in nodes)

    ground_nodes = tuple(range(n - d + 1, n + 1))
    ground = vandermonde(ground_nodes) ** 2 * prod(
        particle_weight(n, K, B, k) for k in ground_nodes)
    return total, ground


def defect_term(n, K, B, d, partition):
    m = n - d + 1
    D = B - n
    dimension = schur_dimension(partition, d)
    return Fraction(
        ((-1) ** sum(partition) * dimension ** 2
         * generalized_pochhammer(-m, partition) ** 2
         * generalized_pochhammer(D + d, partition)),
        (generalized_pochhammer(d, partition) ** 2
         * generalized_pochhammer(D + d - 1, partition)
         * generalized_pochhammer(K - n + d, partition)))


def check_vandermonde_and_terms():
    tests = [(5, 2, 20, 30), (6, 3, 30, 50), (7, 4, 40, 60)]
    for n, d, K, B in tests:
        ground_defects = tuple(range(d))
        for partition in partitions_in_rectangle(d, n - d + 1):
            defects = tuple(partition[d - 1 - i] + i for i in range(d))
            assert vandermonde(defects) == (vandermonde(ground_defects)
                                            * schur_dimension(partition, d))

            direct = Fraction(
                (-1) ** (sum(defects) - d * (d - 1) // 2)
                * schur_dimension(partition, d) ** 2)
            A = K - n + 1
            D = B - n
            for i, defect in enumerate(defects):
                direct *= Fraction(comb(n, defect) ** 2, comb(n, i) ** 2)
                direct *= Fraction(D + defect, D + i)
                direct *= Fraction(rising(A, i), rising(A, defect))
            assert direct == defect_term(n, K, B, d, partition)


def check_full_normalized_sum():
    for n, d, K, B in [(4, 2, 15, 21), (5, 3, 23, 37),
                        (6, 4, 31, 49), (7, 4, 120, 211)]:
        hankel, ground = hankel_and_ground(n, K, B, d)
        schur_sum = sum((defect_term(n, K, B, d, partition)
                         for partition in partitions_in_rectangle(
                             d, n - d + 1)), Fraction(0))
        assert hankel / ground == schur_sum


def check_hypergeometric_normalization_and_beta_factor():
    for d in range(2, 6):
        for width in range(1, 5):
            for partition in partitions_in_rectangle(d, width):
                hook = hook_product(partition)
                dimension = schur_dimension(partition, d)
                assert dimension * hook == generalized_pochhammer(d, partition)

    # A matrix-beta(d,K-n) average multiplies s_lambda(X) by
    # (d)_lambda/(K-n+d)_lambda.  This converts the indicated inner 3F3
    # coefficient into the outer coefficient of Note 1978.
    n, d, K, B = 9, 4, 160, 280
    m, D = n - d + 1, B - n
    for partition in partitions_in_rectangle(d, m):
        sdim = schur_dimension(partition, d)
        hook = hook_product(partition)
        inner = Fraction(
            ((-1) ** sum(partition) * sdim
             * generalized_pochhammer(-m, partition) ** 2
             * generalized_pochhammer(D + d, partition)),
            (hook * generalized_pochhammer(d, partition) ** 2
             * generalized_pochhammer(D + d - 1, partition)))
        beta_moment = Fraction(generalized_pochhammer(d, partition),
                               generalized_pochhammer(K - n + d, partition))
        assert inner * beta_moment == defect_term(
            n, K, B, d, partition)


def audit():
    check_vandermonde_and_terms()
    check_full_normalized_sum()
    check_hypergeometric_normalization_and_beta_factor()


if __name__ == "__main__":
    audit()
    print("Note 1978 defect-Schur hypergeometric audit: PASS")
