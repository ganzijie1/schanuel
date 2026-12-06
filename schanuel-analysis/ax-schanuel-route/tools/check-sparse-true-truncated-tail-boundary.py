#!/usr/bin/env python3
"""Exact checks for Note 1428's sparse-row tail/collision boundary."""

from itertools import product
from math import comb, log, sqrt

import sympy as sp


def deformation_determinant(degree: int) -> sp.Expr:
    t, epsilon = sp.symbols("t epsilon")
    radix = degree + 1
    columns = [(i, j) for j in range(degree + 1)
               for i in range(degree - j + 1)]
    rows = sorted(i * radix + j for i, j in columns)
    cutoff = max(rows)
    true_log = sp.series(sp.log(1 + t), t, 0, cutoff + 1).removeO()
    truncated = sum(sp.Rational((-1) ** (r + 1), r) * t ** r
                    for r in range(1, radix + 1))
    tail = sp.expand(truncated - true_log)

    matrix = []
    for row_degree in rows:
        row = []
        for i, j in columns:
            column = sp.series(
                (true_log + epsilon * tail) ** i * (1 + t) ** j,
                t, 0, cutoff + 1,
            ).removeO()
            row.append(sp.expand(column).coeff(t, row_degree))
        matrix.append(row)
    return sp.factor(sp.Matrix(matrix).det())


def small_deformation_checks() -> None:
    epsilon = sp.symbols("epsilon")
    assert sp.diff(deformation_determinant(1), epsilon) == 0

    determinant = deformation_determinant(2)
    expected = -(405 * epsilon ** 2 - 576 * epsilon + 11) / sp.Integer(12960)
    assert sp.factor(determinant - expected) == 0
    assert sp.expand(determinant).coeff(epsilon, 1) == sp.Rational(2, 45)
    assert determinant.subs(epsilon, 0) == -sp.Rational(11, 12960)
    assert determinant.subs(epsilon, 1) == sp.Rational(1, 81)

    lower = (32 - sqrt(969)) / 45
    upper = (32 + sqrt(969)) / 45
    assert 0 < lower < 1 < upper


def combined_cost(profile: list[int], tail_counts: tuple[int, ...], radix: int) -> int:
    tails = sum(tail_counts)
    collisions = sum(comb(m - u, 2) for m, u in zip(profile, tail_counts))
    return (radix + 1) * tails + collisions


def collision_optimization_checks() -> None:
    for degree in range(1, 8):
        radix = degree + 1
        profile = list(range(degree + 1, 0, -1))
        collision = sum(comb(m, 2) for m in profile)
        assert collision == comb(degree + 2, 3)

        values = []
        for counts in product(*(range(m + 1) for m in profile)):
            values.append(combined_cost(profile, counts, radix))
        assert min(values) == collision

        arithmetic = collision * log(radix)
        if degree >= 2:
            assert arithmetic > collision


def main() -> None:
    small_deformation_checks()
    collision_optimization_checks()
    print("Sparse true/truncated-log boundary checks passed:")
    print("  - D=2 has determinant tail valuation exactly one")
    print("  - a mu=0 analytic-coordinate family crosses the minor discriminant")
    print("  - the optimal tail/collision exponent is binomial(D+2,3)")
    print("  - forced analytic order is cubic, while arithmetic cost is cubic-log")


if __name__ == "__main__":
    main()
