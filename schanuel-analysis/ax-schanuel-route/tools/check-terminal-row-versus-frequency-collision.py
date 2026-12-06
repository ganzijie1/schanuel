#!/usr/bin/env python3
"""Cross-check Notes 1426--1428: terminal-row versus frequency collisions."""

from math import comb

import sympy as sp


def marginal_minimum(n_rows: int, tail_order: int) -> int:
    def count_sum_at_most(bound: int) -> tuple[int, int]:
        if bound < 0:
            return 0, 0
        count = 0
        total = 0
        for a in range(bound // tail_order + 1):
            top_k = bound - tail_order * a
            count += top_k + 1
            total += ((top_k + 1) * tail_order * a
                      + top_k * (top_k + 1) // 2)
        return count, total

    low, high = -1, n_rows - 1
    while high - low > 1:
        middle = (low + high) // 2
        if count_sum_at_most(middle)[0] >= n_rows:
            high = middle
        else:
            low = middle
    count, total = count_sum_at_most(high - 1)
    return total + (n_rows - count) * high


def d2_mapping() -> None:
    epsilon = sp.symbols("epsilon")
    true_centred = -(405 * epsilon ** 2 - 576 * epsilon + 11) / sp.Integer(12960)
    assert sp.expand(true_centred).coeff(epsilon, 1) == sp.Rational(2, 45)

    truncated_centred = sp.factor(true_centred.subs(epsilon, 1 - epsilon))
    expected = (160 + 234 * epsilon - 405 * epsilon ** 2) / sp.Integer(12960)
    assert sp.expand(truncated_centred - expected) == 0

    frequency_profile = [3, 2, 1]
    frequency_collision = sum(comb(m, 2) for m in frequency_profile)
    assert frequency_collision == 4

    # Linear epsilon degree means one terminal a=1 row and five a=0 rows.
    terminal_collision = comb(5, 2) + comb(1, 2)
    tail_order = 4
    assert tail_order + terminal_collision == 14
    assert marginal_minimum(6, 4) == 14
    assert sorted(4 * a + k for a in range(3) for k in range(6))[:6] == [0, 1, 2, 3, 4, 4]


def asymptotic_separation() -> None:
    previous_ratio = 0.0
    for degree in (25, 100, 400, 1600):
        n_rows = comb(degree + 2, 2)
        tail_order = degree + 2
        terminal = marginal_minimum(n_rows, tail_order)
        frequency = comb(degree + 2, 3)
        ratio = terminal / frequency
        assert terminal > frequency
        if previous_ratio:
            assert ratio > previous_ratio
        previous_ratio = ratio
        # terminal/frequency is asymptotic to 2*sqrt(D).
        assert 0.55 < ratio / (2 * degree ** 0.5) < 1.15


def main() -> None:
    d2_mapping()
    asymptotic_separation()
    print("Terminal-row/frequency-collision cross-check passed:")
    print("  - the same D=2 linear tail term has frequency cost 4 and row cost 14")
    print("  - reversing epsilon matches the two determinant polynomials exactly")
    print("  - terminal-row optimization grows as D^(7/2), above D^3")
    print("  - the cubic ledger is a coarser grouping, not an upper bound")


if __name__ == "__main__":
    main()
