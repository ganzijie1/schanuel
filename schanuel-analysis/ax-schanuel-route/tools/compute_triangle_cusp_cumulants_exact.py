"""Exact cusp cumulants for complete reciprocal Ferrers triangles."""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from search_reciprocal_ferrers_order_exact import corrected_column  # noqa: E402


def determinant_polynomial(
    degree: int, kappa: sp.Expr = sp.Integer(1)
) -> tuple[sp.Poly, int, int, int]:
    r = sp.Symbol("r")
    counts = tuple(range(degree + 1, 0, -1))
    pairs = tuple((i, j) for j, count in enumerate(counts) for i in range(count))
    size = len(pairs)
    columns = [corrected_column(i, j, size) for i, j in pairs]
    matrix = sp.zeros(size)
    for row in range(size):
        for col in range(size):
            matrix[row, col] = sum(
                coefficient * kappa**x_power * r ** (x_power - y_power + row)
                for (x_power, y_power), coefficient in columns[col][row].items()
            )
    determinant = sp.polys.matrices.DomainMatrix.from_Matrix(matrix).det().as_expr()
    within = sum(count * (count - 1) // 2 for count in counts)
    cross = size * (size - 1) // 2 - within
    return sp.Poly(determinant, r), within, cross, size


def cumulants(polynomial: sp.Poly, valuation: int, order: int) -> list[sp.Expr]:
    r = polynomial.gens[0]
    leading = polynomial.coeff_monomial(r**valuation)
    coefficients = [
        sp.Rational(polynomial.coeff_monomial(r ** (valuation + q)), leading)
        for q in range(order + 1)
    ]
    formal = sum(coefficients[q] * r**q for q in range(order + 1))
    logarithm = sp.series(sp.log(formal), r, 0, order + 1).removeO().expand()
    return [sp.factor(logarithm.coeff(r, q)) for q in range(1, order + 1)]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-degree", type=int, default=5)
    parser.add_argument("--order", type=int, default=3)
    args = parser.parse_args()
    for degree in range(1, args.maximum_degree + 1):
        started = time.perf_counter()
        polynomial, within, cross, size = determinant_polynomial(degree)
        values = cumulants(polynomial, 2 * within, args.order)
        assert values[0] == cross
        assert values[1] == -sp.Rational(cross, 2)
        third = sp.factor(values[2] / cross) if args.order >= 3 else None
        print(
            f"d={degree} M={size} S={within} T={cross} "
            f"K3/T={third} seconds={time.perf_counter()-started:.2f}",
            flush=True,
        )


if __name__ == "__main__":
    main()
