#!/usr/bin/env python3
"""Exact toy models for the cofactor symbol's order-doubling lift."""

from __future__ import annotations

import argparse

import sympy as sp


def total_order(polynomial, variables):
    poly = sp.Poly(sp.expand(polynomial), *variables)
    if poly.is_zero:
        return sp.oo
    return min(sum(monomial) for monomial, coefficient in poly.terms()
               if coefficient)


def audit(dimension, maximum_power):
    z = sp.symbols(f"z0:{dimension}")
    # n independent equations plus one redundant linear differential whose
    # first nonzero leaf term is quadratic.
    base = [z[i] + z[i] ** 2 for i in range(dimension)]
    coefficients = [sp.Integer(i + 2) for i in range(dimension)]
    quadratic_excess = sum((i + 1) * z[i] ** 2 for i in range(dimension))
    last = sum(coefficients[i] * base[i] for i in range(dimension)) + quadratic_excess

    # The left-kernel/cofactor vector at the origin is
    # (-coefficients[0],...,-coefficients[n-1],1).
    lift = sp.expand(last - sum(coefficients[i] * base[i]
                                for i in range(dimension)))
    assert sp.expand(lift - quadratic_excess) == 0
    assert total_order(lift, z) == 2

    jacobian = sp.Matrix([[sp.diff(function, variable).subs({x: 0 for x in z})
                           for variable in z]
                          for function in base + [last]])
    cofactor = sp.Matrix([[-value for value in coefficients] + [1]])
    assert cofactor * jacobian == sp.zeros(1, dimension)

    powers = []
    for power in range(1, maximum_power + 1):
        order = total_order(sp.expand(lift ** power), z)
        assert order == 2 * power
        powers.append((power, order))

    return {
        "leaf_dimension": dimension,
        "jacobian_rank": jacobian.rank(),
        "cofactor_annihilates_first_jet": True,
        "base_lift_order": 2,
        "power_orders": powers,
    }


def main(maximum_dimension, maximum_power):
    for dimension in range(1, maximum_dimension + 1):
        print(audit(dimension, maximum_power))
    print("PASS: cofactor powers retain nonzero conormal symbols and double leaf order")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-dimension", type=int, default=3)
    parser.add_argument("--maximum-power", type=int, default=6)
    args = parser.parse_args()
    main(args.maximum_dimension, args.maximum_power)
