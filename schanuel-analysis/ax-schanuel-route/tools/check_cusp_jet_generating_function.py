"""Exact generating-function regressions for Note 759."""

from __future__ import annotations

import math

import sympy as sp


s, t, kappa = sp.symbols("s t kappa")


def truncate_t(expression, order: int):
    return sp.series(expression, t, 0, order).removeO().expand()


def jets(i: int, j: int, order: int):
    values = [sp.Integer(1)]
    for _ in range(order - 1):
        current = values[-1]
        values.append(
            sp.expand(s**2 * sp.diff(current, s) + (kappa * i * s**2 - j) * current)
        )
    return values


def forward_difference(values, depth: int):
    return sum(
        (-1) ** (depth - index) * math.comb(depth, index) * values[index]
        for index in range(depth + 1)
    )


def main() -> None:
    order = 6
    h_series = (sp.exp(kappa * s**2 * t / (1 - s * t)) - 1) / s**2
    for i in range(3):
        for j in range(3):
            actual_jets = jets(i, j, order)
            actual = sum(actual_jets[row] * t**row / sp.factorial(row) for row in range(order))
            expected = sp.exp(-j * t + kappa * i * s**2 * t / (1 - s * t))
            assert sp.expand(actual - truncate_t(expected, order)) == 0
    for depth in range(3):
        for j in range(3):
            columns = [jets(i, j, order) for i in range(depth + 1)]
            divided = [
                sp.cancel(
                    forward_difference([columns[i][row] for i in range(depth + 1)], depth)
                    / s ** (2 * depth)
                )
                for row in range(order)
            ]
            actual = sum(divided[row] * t**row / sp.factorial(row) for row in range(order))
            expected = sp.exp(-j * t) * h_series**depth
            assert sp.expand(actual - truncate_t(expected, order)) == 0
    print("cusp jet generating functions: accepted")


if __name__ == "__main__":
    main()
