"""Exact low-degree regression for Note 752's second triangle coefficient."""

from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_small_r_ferrers_leading import a, b, normalized_column, z  # noqa: E402


def main() -> None:
    for degree in range(1, 4):
        counts = tuple(range(degree + 1, 0, -1))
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
        second = determinant.coeff_monomial(z ** (valuation + 2)) / leading
        within = sum(count * (count - 1) // 2 for count in counts)
        cross = size * (size - 1) // 2 - within
        expected = sp.Rational(cross, 2) * (cross - 2 + a * b) / b**2
        assert sp.simplify(second - expected) == 0
        print(f"degree={degree} T={cross} second={sp.factor(second)}")
    print("triangle second cusp coefficient: accepted")


if __name__ == "__main__":
    main()

