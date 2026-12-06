"""Exact regressions for the first relative cusp correction in Note 751."""

from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_small_r_ferrers_leading import (  # noqa: E402
    b,
    normalized_column,
    partitions,
    z,
)


def predicted(counts: tuple[int, ...]) -> sp.Expr:
    result = sp.Integer(0)
    for left, left_count in enumerate(counts):
        for right in range(left + 1, len(counts)):
            right_count = counts[right]
            result += (
                sp.Rational(1, right - left)
                * left_count
                * right_count
                * (left_count - right_count)
            )
    return result / b


def exact_first_relative(counts: tuple[int, ...]) -> sp.Expr:
    pairs = tuple((i, j) for j, count in enumerate(counts) for i in range(count))
    size = len(pairs)
    columns = [normalized_column(i, j, size) for i, j in pairs]
    determinant = sp.Poly(
        sp.Matrix(size, size, lambda row, col: columns[col][row]).det(
            method="domain-ge"
        ),
        z,
    )
    valuation = min(monomial[0] for monomial, _ in determinant.terms())
    leading = determinant.coeff_monomial(z**valuation)
    following = determinant.coeff_monomial(z ** (valuation + 1))
    return sp.factor(following / leading)


def main() -> None:
    checked = 0
    for total in range(1, 9):
        for counts in partitions(total):
            actual = exact_first_relative(counts)
            expected = predicted(counts)
            assert sp.simplify(actual - expected) == 0
            checked += 1
    for degree in range(4):
        counts = tuple(range(degree + 1, 0, -1))
        size = sum(counts)
        within = sum(count * (count - 1) // 2 for count in counts)
        cross = size * (size - 1) // 2 - within
        assert sp.simplify(predicted(counts) - sp.Rational(cross, 1) / b) == 0
    print(f"first cusp correction: accepted ({checked} Ferrers shapes)")


if __name__ == "__main__":
    main()

