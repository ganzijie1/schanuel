#!/usr/bin/env python3
"""Exact monomial ledger for one weight-two excess generator."""

from __future__ import annotations

import argparse
from collections import Counter
from math import comb


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in compositions(total - first, parts - 1):
            yield (first,) + tail


def audit(dimension, degree):
    profile = Counter()
    count = 0
    maximum_weight = 0
    maximizers = []
    for cost in range(degree + 1):
        for exponents in compositions(cost, dimension + 1):
            ordinary = sum(exponents[:-1])
            excess_power = exponents[-1]
            weight = ordinary + 2 * excess_power
            assert weight <= 2 * degree
            profile[weight] += 1
            count += 1
            if weight > maximum_weight:
                maximum_weight = weight
                maximizers = [exponents]
            elif weight == maximum_weight:
                maximizers.append(exponents)
    expected = comb(degree + dimension + 1, dimension + 1)
    assert count == expected
    assert maximum_weight == 2 * degree
    assert maximizers == [(0,) * dimension + (degree,)]
    return {
        "leaf_parameters": dimension,
        "degree_cost": degree,
        "monomial_count": count,
        "maximum_forced_order": maximum_weight,
        "unique_maximizer": maximizers[0],
        "order_profile": dict(sorted(profile.items())),
    }


def main(maximum_dimension, maximum_degree):
    for dimension in range(1, maximum_dimension + 1):
        print(audit(dimension, maximum_degree))
    print("PASS: one excess generator gives exactly the sharp factor-two ledger")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-dimension", type=int, default=4)
    parser.add_argument("--maximum-degree", type=int, default=6)
    args = parser.parse_args()
    main(args.maximum_dimension, args.maximum_degree)
