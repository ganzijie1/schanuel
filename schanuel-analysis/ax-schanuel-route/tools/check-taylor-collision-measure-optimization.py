"""Finite ledgers for Note 1628; this does not prove an open theorem."""

from fractions import Fraction
from itertools import product
from math import comb, log

import sympy as sp


def check_box_dimension() -> None:
    for a in range(31):
        for b in range(31):
            columns = (a + 1) * (b + 1)
            linear_degree = a + b
            assert 4 * columns <= (linear_degree + 2) ** 2


def partitions(total: int, groups: int):
    for cuts in product(range(total + 1), repeat=groups):
        if sum(cuts) == total:
            yield cuts


def check_collision_bound() -> None:
    for total in range(10):
        for groups in range(1, 5):
            for sizes in partitions(total, groups):
                collisions = sum(comb(size, 2) for size in sizes)
                assert collisions <= comb(total, 2)


def check_weighted_regions() -> None:
    for weight_x in range(1, 6):
        for weight_y in range(1, 6):
            for cutoff in range(1, 30):
                points = [
                    (i, j)
                    for i in range(cutoff // weight_x + 1)
                    for j in range(cutoff // weight_y + 1)
                    if weight_x * i + weight_y * j <= cutoff
                ]
                extent_x = max(i for i, _ in points)
                extent_y = max(j for _, j in points)
                assert len(points) <= (extent_x + 1) * (extent_y + 1)
                assert 4 * len(points) <= (extent_x + extent_y + 2) ** 2


def check_optimized_ratio() -> None:
    previous = None
    for degree in range(8, 501):
        max_rows = (degree + 2) ** 2 // 4
        ratio = max_rows * log(degree + 2) / degree**3
        bound = Fraction((degree + 2) ** 2, 4 * degree**2) * log(degree + 2) / degree
        assert ratio <= bound + 1e-15
        if degree >= 50 and previous is not None:
            # The asymptotic deficit is decreasing on this checked range.
            assert ratio < previous
        if degree >= 50:
            previous = ratio
    assert ratio < 0.02


def check_break_even_local_surplus() -> None:
    for degree in (20, 50, 100, 250, 500):
        max_rows = (degree + 2) ** 2 / 4
        required = degree**3 / (max_rows * log(degree + 2))
        asymptotic_scale = degree / log(degree + 2)
        assert required >= 2 * asymptotic_scale


def check_relation_prime_contact() -> None:
    x, y, alpha = sp.symbols("x y alpha")
    relation = x**2 + y + 1
    transverse = sp.diff(relation, x) + alpha * y * sp.diff(relation, y)

    def derivation(expr):
        return sp.expand(sp.diff(expr, x) + alpha * y * sp.diff(expr, y))

    for order in range(1, 7):
        auxiliary = relation**order * (x + y + 2)
        derivative = auxiliary
        for _ in range(order):
            derivative = derivation(derivative)
        residue_expected = (
            sp.factorial(order)
            * transverse**order
            * (x + y + 2)
        )
        remainder = sp.rem(
            sp.Poly(derivative - residue_expected, x),
            sp.Poly(relation, x),
        )
        assert remainder.as_expr().expand() == 0


if __name__ == "__main__":
    check_box_dimension()
    check_collision_bound()
    check_weighted_regions()
    check_optimized_ratio()
    check_break_even_local_surplus()
    check_relation_prime_contact()
    print("Note 1628 Taylor-collision optimization checks passed.")
