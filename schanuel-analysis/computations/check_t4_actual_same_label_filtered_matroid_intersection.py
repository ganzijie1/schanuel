#!/usr/bin/env python3
"""Exact low-memory checks for the filtered same-label parity audit."""

from fractions import Fraction
from itertools import combinations


def rank(rows):
    """Exact row rank over Q."""
    a = [[Fraction(x) for x in row] for row in rows]
    if not a:
        return 0
    m, n = len(a), len(a[0])
    pivot_row = 0
    for col in range(n):
        pivot = next((i for i in range(pivot_row, m) if a[i][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][col]
        a[pivot_row] = [x / scale for x in a[pivot_row]]
        for i in range(m):
            if i != pivot_row and a[i][col]:
                scale = a[i][col]
                a[i] = [x - scale * y for x, y in zip(a[i], a[pivot_row])]
        pivot_row += 1
        if pivot_row == m:
            break
    return pivot_row


def common_hub_countermodel(d=6, target_r=3):
    """High ordinary ranks with same-label parity number exactly one."""
    assert d >= 2 * target_r and target_r >= 2
    dimension = d + 1
    l_rows, r_rows = [], []
    for i in range(1, d + 1):
        l = [0] * dimension
        l[i] = 1
        rr = l[:]
        rr[0] = 1
        l_rows.append(l)
        r_rows.append(rr)

    assert rank(l_rows) == d
    assert rank(r_rows) == d
    assert rank(l_rows + r_rows) == d + 1 >= 2 * target_r

    # theta=1 is the actual sum layer; several other generic layers behave
    # identically.  theta=-1 is intentionally excluded.
    for theta in (-3, -2, 0, 1, 2, 5):
        q_rows = [
            [x + theta * y for x, y in zip(l, rr)]
            for l, rr in zip(l_rows, r_rows)
        ]
        assert rank(q_rows) == d

    for i in range(d):
        assert rank([l_rows[i], r_rows[i]]) == 2

    maximum_paired = 0
    for size in range(1, d + 1):
        for labels in combinations(range(d), size):
            paired = [l_rows[i] for i in labels] + [r_rows[i] for i in labels]
            assert rank(paired) == size + 1
            if rank(paired) == 2 * size:
                maximum_paired = max(maximum_paired, size)
    assert maximum_paired == 1

    # Omega = u wedge e_0 is decomposable, hence Omega^2=0.  In matrix
    # language every specialization has alternating-matrix rank at most two.
    for z in ([1] * d, list(range(1, d + 1)), [1, -1, 2, -2, 3, -3]):
        omega = [[0] * dimension for _ in range(dimension)]
        for i, coefficient in enumerate(z, start=1):
            omega[i][0] += coefficient
            omega[0][i] -= coefficient
        assert rank(omega) == 2
    return maximum_paired


def filtered_vandermonde_check(max_r=5):
    """Check the block-triangular filtered lemma on exact examples."""
    for r in range(1, max_r + 1):
        primes = [2, 3, 5, 7, 11][:r]
        # Coordinates: quotient next jets first, deep-kernel coordinates last.
        l_rows, r_rows = [], []
        for row_index, p in enumerate(primes):
            vandermonde = [p**j for j in range(r)]
            l_rows.append(vandermonde + [0] * r)
            # Arbitrary quotient contamination is allowed in R.  Its
            # restriction to K is another Vandermonde packet.
            quotient_junk = [(row_index + 1) * (j + 2) for j in range(r)]
            r_rows.append(quotient_junk + vandermonde)
        assert rank([row[:r] for row in l_rows]) == r
        assert all(all(x == 0 for x in row[r:]) for row in l_rows)
        assert rank([row[r:] for row in r_rows]) == r
        assert rank(l_rows + r_rows) == 2 * r


def matroid_intersection_check():
    """Verify max common independence equals the rank min-max on a toy pair."""
    # Four common labels, with deliberately different dependence patterns.
    left = [
        [1, 0, 0],
        [0, 1, 0],
        [1, 1, 0],
        [0, 0, 1],
    ]
    right = [
        [1, 0, 0],
        [1, 0, 0],
        [0, 1, 0],
        [0, 0, 1],
    ]
    labels = tuple(range(4))

    maximum = 0
    for size in range(5):
        for subset in combinations(labels, size):
            if rank([left[i] for i in subset]) == size and rank(
                [right[i] for i in subset]
            ) == size:
                maximum = max(maximum, size)

    min_max = 4
    for size in range(5):
        for subset in combinations(labels, size):
            chosen = set(subset)
            complement = [i for i in labels if i not in chosen]
            value = rank([left[i] for i in subset]) + rank(
                [right[i] for i in complement]
            )
            min_max = min(min_max, value)
    assert maximum == min_max == 3
    return maximum


def main():
    maximum_paired = common_hub_countermodel()
    filtered_vandermonde_check()
    common_size = matroid_intersection_check()
    print("common-hub ordinary-rank countermodel: PASS")
    print(f"maximum paired size in countermodel: {maximum_paired}")
    print("filtered Vandermonde block lemma (r=1..5): PASS")
    print(f"matroid-intersection min-max toy value: {common_size}")
    print("all exact low-memory checks: PASS")


if __name__ == "__main__":
    main()
