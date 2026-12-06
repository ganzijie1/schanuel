"""Exact Ferrers coefficient-envelope checks for Note 756."""

from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_small_r_ferrers_leading import partitions  # noqa: E402
from search_reciprocal_ferrers_order_exact import corrected_column  # noqa: E402


S = sp.Symbol("s")


def determinant_polynomial(
    counts: tuple[int, ...], kappa: sp.Rational
) -> tuple[sp.Poly, int]:
    pairs = tuple((i, j) for j, count in enumerate(counts) for i in range(count))
    size = len(pairs)
    columns = [corrected_column(i, j, size) for i, j in pairs]
    matrix = sp.zeros(size)
    for row in range(size):
        for col in range(size):
            matrix[row, col] = sum(
                int(coefficient)
                * kappa**x_power
                * S ** (x_power - y_power + row)
                for (x_power, y_power), coefficient in columns[col][row].items()
            )
    determinant = sp.polys.matrices.DomainMatrix.from_Matrix(matrix).det()
    expression = (
        determinant.as_expr()
        if hasattr(determinant, "as_expr")
        else sp.Rational(determinant)
    )
    within = sum(count * (count - 1) // 2 for count in counts)
    return sp.Poly(expression, S), within


def check_shape(counts: tuple[int, ...], kappa: sp.Rational) -> None:
    polynomial, within = determinant_polynomial(counts, kappa)
    size = sum(counts)
    valuation = 2 * within
    leading = polynomial.coeff_monomial(S**valuation)
    assert leading != 0
    for index in range(1, polynomial.degree() - valuation + 1):
        coefficient = abs(
            sp.Rational(
                polynomial.coeff_monomial(S ** (valuation + index)), leading
            )
        )
        assert coefficient * sp.factorial(index) <= size ** (3 * index)
        assert coefficient <= (2 * size**4) ** index


def check_range(maximum: int, kappa: sp.Rational) -> int:
    checked = 0
    for total in range(1, maximum + 1):
        for counts in partitions(total):
            check_shape(counts, kappa)
            checked += 1
    return checked


def main() -> None:
    at_one = check_range(10, sp.Rational(1))
    at_half = check_range(8, sp.Rational(1, 2))
    assert (at_one, at_half) == (138, 66)
    print(
        f"Ferrers cubic factorial envelope: accepted "
        f"({at_one} shapes at kappa=1; {at_half} at kappa=1/2)"
    )


if __name__ == "__main__":
    main()
