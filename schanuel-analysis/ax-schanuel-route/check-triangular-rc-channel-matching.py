"""Verify rank capacity and Kummer cost of triangular two-order channels."""

import itertools
from math import comb


for r in range(0, 9):
    channels = [(a, b) for a in range(r + 1) for b in range(r + 1 - a)]
    n = len(channels)
    assert n == comb(r + 2, 2)

    degrees_left = sorted(b for a, b in channels)
    degrees_right = sorted(a for a, b in channels)
    assert degrees_left == degrees_right

    sorted_cost = sum(max(h - d, 0) for h, d in enumerate(degrees_left))
    expected = comb(n, 2) - comb(r + 2, 3)
    assert sorted_cost == expected

    # Exhaustion is feasible in the first nontrivial cases and confirms the
    # monotone matching used in the general Monge argument.
    if n <= 8:
        minimum = min(
            sum(max(h - permutation[h], 0) for h in range(n))
            for permutation in itertools.permutations(degrees_left)
        )
        assert minimum == expected

    total_derivative_order = sum(a + b for a, b in channels)
    assert total_derivative_order == 2 * comb(r + 2, 3)

print("triangular RC channel capacity, Kummer matching, and jet order verified")
