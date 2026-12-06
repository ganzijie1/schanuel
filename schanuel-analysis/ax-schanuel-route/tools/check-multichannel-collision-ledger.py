#!/usr/bin/env python3
"""Checks for Note 1444's multichannel collision/extraction ledger."""

from itertools import product
from math import comb
from random import Random

import sympy as sp


def independent(vectors):
    if not vectors:
        return True
    return sp.Matrix.hstack(*vectors).rank() == len(vectors)


def support_min(coefficients, weights):
    """Minimum weighted degree of a nonzero coefficient wedge."""
    channels = len(coefficients)
    best = None
    for orders in product(*[range(len(row)) for row in coefficients]):
        vectors = [coefficients[c][orders[c]] for c in range(channels)]
        if independent(vectors):
            cost = sum(weights[c] * orders[c] for c in range(channels))
            best = cost if best is None else min(best, cost)
    return best


def unit_vector(dimension, index):
    vector = sp.zeros(dimension, 1)
    vector[index] = 1
    return vector


def regular_rank_r_channels(r, m):
    """Balanced copies of r carriers with independent successive jets."""
    multiplicities = [m // r + (1 if h < m % r else 0) for h in range(r)]
    depth = max(multiplicities, default=0)
    basis = [[unit_vector(r * depth, h * depth + k) for k in range(depth)]
             for h in range(r)]
    channels = []
    for h, count in enumerate(multiplicities):
        channels.extend([basis[h][:] for _ in range(count)])
    return channels


def main():
    # Independent directions: repeated s=0 rows are independent, collision 0.
    e0, e1, e2, e3 = [unit_vector(4, i) for i in range(4)]
    independent_channels = [[e0], [e1]]
    assert support_min(independent_channels, [1, 1]) == 0

    # Identical channels: the first support uses distinct orders.  For m
    # copies with independent e_0,...,e_(m-1), it is binom(m,2).
    for m in range(1, 5):
        basis = [unit_vector(m, i) for i in range(m)]
        copies = [basis[:] for _ in range(m)]
        assert support_min(copies, [1] * m) == m * (m - 1) // 2
        assert not independent([copies[c][0] for c in range(m)]) if m > 1 else True

    # In a regular rank-r carrier module the collision minimum and cheapest
    # extraction multiset are both sum floor(k/r).
    for r in range(1, 5):
        for m in range(1, 9):
            channels = regular_rank_r_channels(r, m)
            expected = sum(k // r for k in range(m))
            multiplicities = [m // r + (1 if h < m % r else 0)
                              for h in range(r)]
            assert sum(comb(n, 2) for n in multiplicities) == expected
            if m <= 5:
                assert support_min(channels, [1] * m) == expected

    # Channels agree at order zero and split at order one.  Repeated s=1 is
    # independent, but costs 2 while collision support costs only 1.
    split_channels = [[e0, e1], [e0, e2]]
    assert support_min(split_channels, [1, 1]) == 1
    assert independent([split_channels[0][1], split_channels[1][1]])
    assert 1 + 1 >= support_min(split_channels, [1, 1])

    # Pointwise common line: F and (1+t)F have zero same-t wedge, while
    # coefficient rows at orders 0 and 1 are independent.
    F = [e0, e1, e2]
    weighted_F = [e0, e1 + e0, e2 + e1]
    common_line = [F, weighted_F]
    assert support_min(common_line, [1, 1]) == 1
    assert independent([F[0], weighted_F[1]])
    t = sp.symbols("t")
    f_poly = e0 + t * e1 + t ** 2 * e2
    weighted_poly = (1 + t) * f_poly
    assert sp.Matrix.hstack(f_poly, weighted_poly).rank() == 1

    # Exhaustive selected-order audit: every nonzero selected wedge is a
    # feasible support tuple, for both common and unequal radius weights.
    rng = Random(1444)
    for channels in range(1, 5):
        dimension = channels + 2
        depth = 3
        for _ in range(8):
            coefficients = []
            for _c in range(channels):
                row = []
                for _k in range(depth):
                    row.append(sp.Matrix([rng.randrange(-2, 3)
                                          for _d in range(dimension)]))
                coefficients.append(row)
            weights = [rng.randrange(1, 5) for _c in range(channels)]
            minimum = support_min(coefficients, weights)
            for orders in product(range(depth), repeat=channels):
                selected = [coefficients[c][orders[c]] for c in range(channels)]
                if independent(selected):
                    extraction = sum(weights[c] * orders[c]
                                     for c in range(channels))
                    assert minimum is not None and minimum <= extraction

    print("PASS: multichannel complex collision never exceeds extraction")


if __name__ == "__main__":
    main()
