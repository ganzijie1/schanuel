#!/usr/bin/env python3
"""Exact Ferrers Hall counterexamples for Note 1838."""

import argparse
from functools import lru_cache
from math import comb


@lru_cache(None)
def stirling2(n, k):
    if n == k == 0:
        return 1
    if n == 0 or k < 0 or k > n:
        return 0
    return stirling2(n - 1, k - 1) + k * stirling2(n - 1, k)


@lru_cache(None)
def stirling1(n, k):
    if n == k == 0:
        return 1
    if n == 0 or k < 0 or k > n:
        return 0
    return stirling1(n - 1, k - 1) + (n - 1) * stirling1(n - 1, k)


@lru_cache(None)
def normalized_entry(n, i, j):
    """D^n(U^i V^j)(0)/(i!j!), with U=e^(2t)-1 and V=-log(1-t)."""
    return sum(
        comb(n, a) * stirling2(a, i) * 2**a * stirling1(n - a, j)
        for a in range(n + 1)
    )


def valuation(value, prime):
    if value == 0:
        return 10**9
    value = abs(value)
    answer = 0
    while value % prime == 0:
        answer += 1
        value //= prime
    return answer


def partitions(total, ceiling=None):
    if total == 0:
        yield ()
        return
    ceiling = min(total, ceiling or total)
    for first in range(ceiling, 0, -1):
        for tail in partitions(total - first, first):
            yield (first,) + tail


def ferrers_shape(partition):
    return [
        (i, j)
        for i, row_length in enumerate(partition)
        for j in range(row_length)
    ]


def graph(shape, prime, column_minimum=False):
    size = len(shape)
    values = [
        [valuation(normalized_entry(row, i, j), prime) for row in range(size)]
        for i, j in shape
    ]
    levels = [min(column) for column in values]
    target = levels if column_minimum else [0] * size
    neighbours = [
        [row for row in range(size) if values[column][row] == target[column]]
        for column in range(size)
    ]
    return neighbours, levels


def maximum_matching(neighbours):
    size = len(neighbours)
    row_match = [-1] * size
    column_match = [-1] * size

    def augment(column, seen):
        for row in neighbours[column]:
            if seen[row]:
                continue
            seen[row] = True
            if row_match[row] < 0 or augment(row_match[row], seen):
                row_match[row] = column
                column_match[column] = row
                return True
        return False

    for column in range(size):
        augment(column, [False] * size)
    return column_match, row_match


def matching_rank(shape, prime, column_minimum=False):
    neighbours, levels = graph(shape, prime, column_minimum)
    column_match, row_match = maximum_matching(neighbours)
    return sum(row >= 0 for row in column_match), neighbours, levels, column_match, row_match


def hall_witness(neighbours, column_match, row_match):
    left = {column for column, row in enumerate(column_match) if row < 0}
    right = set()
    queue = list(left)
    while queue:
        column = queue.pop()
        for row in neighbours[column]:
            if column_match[column] == row:
                continue
            if row not in right:
                right.add(row)
                mate = row_match[row]
                if mate >= 0 and mate not in left:
                    left.add(mate)
                    queue.append(mate)
    full_neighbourhood = {row for column in left for row in neighbours[column]}
    assert full_neighbourhood == right
    return left, right


def audit_prime_three_minima():
    # Raw unit graph: every p=3 Ferrers shape below size 18 has a matching.
    for size in range(1, 18):
        for partition in partitions(size):
            shape = ferrers_shape(partition)
            assert matching_rank(shape, 3)[0] == size

    shape18 = ferrers_shape((9, 9))
    rank, neighbours, levels, column_match, row_match = matching_rank(shape18, 3)
    assert rank == 17
    isolated = shape18.index((1, 8))
    assert neighbours[isolated] == []
    assert levels[isolated] == 1

    # Dividing each column by its own minimum valuation repairs this example.
    rank_scaled, scaled_neighbours, scaled_levels, _, _ = matching_rank(
        shape18, 3, column_minimum=True
    )
    assert rank_scaled == 18
    assert scaled_levels[isolated] == 1
    assert scaled_neighbours[isolated] == [11, 13, 15, 16, 17]

    # Even columnwise lifting fails: exhaustive p=3 minimum is size 27.
    for size in range(1, 27):
        for partition in partitions(size):
            shape = ferrers_shape(partition)
            assert matching_rank(shape, 3, column_minimum=True)[0] == size

    partition27 = (12, 9, 6)
    shape27 = ferrers_shape(partition27)
    rank, neighbours, levels, column_match, row_match = matching_rank(
        shape27, 3, column_minimum=True
    )
    assert rank == 26
    assert levels == [0] * 27
    left, right = hall_witness(neighbours, column_match, row_match)
    assert {shape27[column] for column in left} == {(1, 8), (2, 5)}
    assert right == {26}
    for pair in ((1, 8), (2, 5)):
        assert neighbours[shape27.index(pair)] == [26]


def phi_jets(length):
    """Ordinary V-derivatives of exp(2(1-exp(-V)))-1."""
    y = [0] + [2 * (-1) ** (n + 1) for n in range(1, length)]
    exponential = [1]
    for n in range(1, length):
        exponential.append(
            sum(comb(n - 1, k - 1) * y[k] * exponential[n - k] for k in range(1, n + 1))
        )
    exponential[0] -= 1
    return exponential


def audit_digit_explanation():
    phi = phi_jets(10)
    assert phi[9] == 2382 and phi[9] % 3 == 0
    # In V-divided powers, the coefficient of e_(8+m) in U e_8 is
    # phi_m * C(8+m,m).  Carries kill m=1,...,8; phi_9 kills the next term.
    for m in range(1, 9):
        assert comb(8 + m, m) % 3 == 0
    assert comb(17, 9) % 3 != 0
    assert phi[9] * comb(17, 9) % 3 == 0
    for row in range(18):
        assert normalized_entry(row, 1, 8) % 3 == 0


def audit_axis_theorem():
    # The two one-axis Ferrers chains are triangular with unique matching.
    for size in range(1, 31):
        horizontal = [(0, j) for j in range(size)]
        vertical = [(i, 0) for i in range(size)]
        for prime in (3, 5, 7, 11):
            for shape in (horizontal, vertical):
                rank, _, _, _, _ = matching_rank(shape, prime)
                assert rank == size
        for n in range(size):
            assert normalized_entry(n, 0, n) == 1
            assert normalized_entry(n, n, 0) == 2**n


def audit_all_odd_primes_below_18():
    # If a prime divides no nonzero entry in the finite window, its support
    # graph equals the characteristic-zero support graph.  It is therefore
    # enough to factor all nonzero entries and test their odd prime divisors.
    from sympy import factorint

    candidates = set()
    for row in range(17):
        for i in range(row + 1):
            for j in range(row - i + 1):
                value = abs(normalized_entry(row, i, j))
                if value:
                    candidates.update(prime for prime in factorint(value) if prime % 2)

    shapes = [
        ferrers_shape(partition)
        for size in range(1, 18)
        for partition in partitions(size)
    ]
    # Characteristic-zero support itself has a matching in each case.
    huge_prime = 10**18 + 3
    for shape in shapes:
        # huge_prime exceeds every entry in this finite window and need not
        # be prime: only equality to zero is used because no entry is divisible.
        neighbours = [
            [row for row in range(len(shape)) if normalized_entry(row, i, j) != 0]
            for i, j in shape
        ]
        assert sum(row >= 0 for row in maximum_matching(neighbours)[0]) == len(shape)
    for prime in candidates:
        for shape in shapes:
            assert matching_rank(shape, prime)[0] == len(shape)
    assert len(candidates) == 348


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--extended", action="store_true")
    args = parser.parse_args()

    audit_prime_three_minima()
    audit_digit_explanation()
    audit_axis_theorem()
    if args.extended:
        audit_all_odd_primes_below_18()

    print("PASS: raw and column-lifted Ferrers Hall counterexamples verified")
    print("p=3 raw minimum: size 18, shape (9,9), isolated column (1,8)")
    print("p=3 column-minimum lift minimum: size 27, shape (12,9,6)")
    if args.extended:
        print("all 348 relevant odd primes verify no raw failure below size 18")


if __name__ == "__main__":
    main()
