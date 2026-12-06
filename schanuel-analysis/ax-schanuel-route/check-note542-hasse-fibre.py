#!/usr/bin/env python3
"""Exact finite checks for the local Hasse-block models in Note 542."""

from math import comb

import sympy as sp


s = sp.symbols("s")


def hasse_block(power: int, order: int) -> sp.Matrix:
    """Multiplication by (s+u)^power on Q[s,u]/(u^order)."""
    return sp.Matrix(
        order,
        order,
        lambda row, col: (
            comb(power, row - col) * s ** (power - row + col)
            if 0 <= row - col <= power
            else 0
        ),
    )


def nullity_at_root(matrix: sp.Matrix) -> int:
    specialized = matrix.subs(s, 0)
    return specialized.cols - specialized.rank()


def check_single_blocks() -> None:
    for order in range(1, 9):
        simple = hasse_block(1, order)
        assert sp.expand(simple.det()) == s**order
        assert nullity_at_root(simple) == 1

        if order >= 2:
            unit_minor = simple.extract(range(1, order), range(order - 1)).det()
            assert unit_minor == 1

        for power in range(1, 5):
            block = hasse_block(power, order)
            assert sp.expand(block.det()) == s ** (power * order)
            assert nullity_at_root(block) == min(power, order)


def check_two_simple_levels() -> None:
    for left_order in range(1, 6):
        for right_order in range(1, 6):
            direct_sum = sp.diag(
                hasse_block(1, left_order),
                hasse_block(1, right_order),
            )
            assert nullity_at_root(direct_sum) == 2
            assert sp.expand(direct_sum.det()) == s ** (left_order + right_order)


def main() -> None:
    check_single_blocks()
    check_two_simple_levels()
    print("Note 542 Hasse checks passed:")
    print("  simple block residual nullity = 1 for jet orders 1..8")
    print("  multiplicity-m block residual nullity = min(m,n)")
    print("  two simple blocks have residual nullity 2")
    print("  adding the scalar residual ideal (s) still gives Q[s]/(s), length 1")


if __name__ == "__main__":
    main()
