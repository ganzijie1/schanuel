"""Exact regressions for the all-shape small-r Ferrers leading term."""

from __future__ import annotations

import itertools
import math

import sympy as sp


z, a, b = sp.symbols("z a b")


def normalized_column(i: int, j: int, size: int) -> list[sp.Expr]:
    values = [sp.Integer(1)]
    rho = -a * i * z**2 + b * j
    for _ in range(size - 1):
        current = values[-1]
        values.append(sp.expand(-z**2 * sp.diff(current, z) + rho * current))
    return values


def predicted(counts: tuple[int, ...]) -> tuple[int, sp.Expr]:
    within = sum(math.comb(count, 2) for count in counts)
    coefficient = (-1) ** within * a**within
    for count in counts:
        for q in range(1, count):
            coefficient *= sp.factorial(q)
    for left in range(len(counts)):
        for right in range(left + 1, len(counts)):
            coefficient *= (b * (right - left)) ** (counts[left] * counts[right])
    return 2 * within, sp.expand(coefficient)


def check(counts: tuple[int, ...]) -> None:
    pairs = tuple((i, j) for j, count in enumerate(counts) for i in range(count))
    size = len(pairs)
    columns = [normalized_column(i, j, size) for i, j in pairs]
    determinant = sp.Poly(
        sp.Matrix(size, size, lambda row, column: columns[column][row]).det(method="domain-ge"),
        z,
    )
    valuation = min(monomial[0] for monomial, _coefficient in determinant.terms())
    leading = determinant.coeff_monomial(z**valuation)
    expected_valuation, expected_leading = predicted(counts)
    assert valuation == expected_valuation
    assert sp.expand(leading - expected_leading) == 0
    print(
        f"counts={counts} size={size} valuation={valuation} leading={leading}",
        flush=True,
    )


def partitions(total: int, maximum: int | None = None):
    if total == 0:
        yield ()
        return
    if maximum is None:
        maximum = total
    for first in range(min(total, maximum), 0, -1):
        for tail in partitions(total - first, first):
            yield (first,) + tail


def main() -> None:
    for total in range(1, 9):
        for counts in partitions(total):
            check(counts)
    print("small-r Ferrers leading-term regressions: accepted")


if __name__ == "__main__":
    main()
