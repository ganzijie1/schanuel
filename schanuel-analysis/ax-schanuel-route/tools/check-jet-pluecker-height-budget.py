#!/usr/bin/env python3
"""Audit degree/naive-height upper bounds for presentation-level jet minors."""

from __future__ import annotations

import argparse
from math import comb, factorial, log

import sympy as sp


def columns(n, degree):
    return comb(degree + n + 1, n + 1)


def rows(n, order):
    return comb(order + n - 1, n)


def largest_order(n, degree):
    count = columns(n, degree)
    order = 1
    while rows(n, order + 1) < count:
        order += 1
    assert rows(n, order) < count <= rows(n, order + 1)
    return order


def bounds(n, degree, equation_degree, vector_field_degree,
           equation_l1, derivation_l1):
    order = largest_order(n, degree)
    rank_bound = rows(n, order)
    jet_degree = (
        degree * equation_degree
        + (order - 1) * (vector_field_degree - 1)
    )
    assert jet_degree >= 1
    # ||D^alpha f^beta||_1 <= F^D C^t Delta^t, t<T.
    entry_log_l1 = (
        degree * log(equation_l1)
        + (order - 1) * (log(derivation_l1) + log(jet_degree))
    )
    minor_degree = rank_bound * jet_degree
    minor_log_l1 = log(factorial(rank_bound)) + rank_bound * entry_log_l1
    return {
        "n": n,
        "D": degree,
        "T": order,
        "rank_bound": rank_bound,
        "entry_degree_bound": jet_degree,
        "minor_degree_bound": minor_degree,
        "minor_log_l1_bound": minor_log_l1,
        "degree_bound_over_T": minor_degree / order,
        "log_l1_bound_over_T": minor_log_l1 / order,
    }


def no_lower_bound_examples(power):
    t = sp.symbols("t")
    constant_kernel = sp.Matrix([[1, t**power, 0], [0, 1, 0]])
    assert constant_kernel.rank() == 2
    assert constant_kernel * sp.Matrix([0, 0, 1]) == sp.zeros(2, 1)
    minors = [
        sp.expand(constant_kernel[:, [j for j in range(3) if j != omitted]].det())
        for omitted in range(3)
    ]
    assert minors == [0, 0, 1]

    base = sp.Matrix([[1, t]])
    scaled = t**power * base
    base_pluecker = sp.Matrix([-t, 1])
    scaled_pluecker = t**power * base_pluecker
    assert base * base_pluecker == sp.zeros(1, 1)
    assert scaled * scaled_pluecker == sp.zeros(1, 1)
    assert scaled_pluecker[0] * base_pluecker[1] == (
        scaled_pluecker[1] * base_pluecker[0]
    )
    return {
        "high_degree_entries_but_constant_kernel": True,
        "constant_kernel_maximal_minors": [str(value) for value in minors],
        "row_scaling_inflates_affine_pluecker_by_degree": power,
        "projective_kernel_unchanged": True,
    }


def main(maximum_arity, sample_degree):
    reports = [
        bounds(n, sample_degree, equation_degree=3,
               vector_field_degree=1, equation_l1=5, derivation_l1=3)
        for n in range(1, maximum_arity + 1)
    ]
    for report in reports:
        print(report)
    print(no_lower_bound_examples(sample_degree))
    print("PASS: Pluecker degree/height upper budget and no-lower-bound examples")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-arity", type=int, default=4)
    parser.add_argument("--sample-degree", type=int, default=20)
    args = parser.parse_args()
    main(args.maximum_arity, args.sample_degree)
