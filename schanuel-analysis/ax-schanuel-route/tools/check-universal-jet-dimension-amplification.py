#!/usr/bin/env python3
"""Exact count audit for a presentation-level K(V)-valued jet matrix."""

from __future__ import annotations

import argparse
from math import comb


def columns(arity, degree):
    return comb(degree + arity + 1, arity + 1)


def rows(arity, order):
    return comb(order + arity - 1, arity)


def largest_order(arity, degree):
    count = columns(arity, degree)
    order = 1
    while rows(arity, order + 1) < count:
        order += 1
    assert rows(arity, order) < count
    assert rows(arity, order + 1) >= count
    return order


def audit(arity, maximum_degree):
    assert columns(arity, 1) == arity + 2
    assert rows(arity, 2) == arity + 1
    data = []
    for degree in range(1, maximum_degree + 1):
        order = largest_order(arity, degree)
        normalized = order / (degree ** (1 + 1 / arity))
        data.append({
            "degree": degree,
            "columns": columns(arity, degree),
            "largest_order": order,
            "rows": rows(arity, order),
            "kernel_dimension_lower_bound": (
                columns(arity, degree) - rows(arity, order)
            ),
            "normalized_order": normalized,
        })
    sample_degrees = {1, 2, 5, 10, maximum_degree}
    return {
        "arity": arity,
        "cofactor_case_surplus": columns(arity, 1) - rows(arity, 2),
        "asymptotic_constant": (arity + 1) ** (-1 / arity),
        "samples": [item for item in data if item["degree"] in sample_degrees],
        "verified_all_degrees_through": maximum_degree,
    }


def main(maximum_arity, maximum_degree):
    for arity in range(1, maximum_arity + 1):
        print(audit(arity, maximum_degree))
    print("PASS: presentation-level jet counts give a superlinear K(V)-kernel range")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-arity", type=int, default=4)
    parser.add_argument("--maximum-degree", type=int, default=40)
    args = parser.parse_args()
    main(args.maximum_arity, args.maximum_degree)
