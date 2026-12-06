"""Exact exploration of the reciprocal Ferrers Lambda_3 Wronskians.

For f_(i,j)(r) = exp(a*i*r + b*j/r), write

    q_n(i,j) = r^(2*n) f_(i,j)^(n)(r) / f_(i,j)(r).

Then q_0 = 1 and

    q_(n+1) = r^2 q_n' + (a*i*r^2 - b*j - 2*n*r) q_n.

Consequently det(q_n(i,j)) is the normalized Wronskian multiplied by
r^(m*(m-1)).  The recurrence keeps every entry polynomial and makes exact
factorization substantially cheaper than differentiating exponentials.
"""

from __future__ import annotations

import argparse
import time

import sympy as sp


r, a, b = sp.symbols("r a b")
x, y = sp.symbols("x y")

PAIRS = (
    (0, 0),
    (0, 1),
    (1, 0),
    (0, 2),
    (1, 1),
    (2, 0),
    (1, 2),
    (2, 1),
    (3, 0),
    (0, 3),
    (2, 2),
    (1, 3),
    (4, 0),
    (3, 1),
    (0, 4),
    (2, 3),
    (3, 2),
    (1, 4),
    (5, 0),
    (4, 1),
    (0, 5),
    (5, 1),
    (6, 0),
    (4, 2),
    (2, 4),
    (1, 5),
    (0, 6),
    (3, 3),
)


def scaled_derivative_column(i: int, j: int, size: int) -> list[sp.Expr]:
    values = [sp.Integer(1)]
    for order in range(size - 1):
        current = values[-1]
        following = (
            r**2 * sp.diff(current, r)
            + (a * i * r**2 - b * j - 2 * order * r) * current
        )
        values.append(sp.expand(following))
    return values


def scaled_wronskian(size: int) -> sp.Expr:
    columns = [scaled_derivative_column(i, j, size) for i, j in PAIRS[:size]]
    matrix = sp.Matrix(size, size, lambda row, col: columns[col][row])
    return sp.factor(matrix.det(method="domain-ge"))


def log_derivative_column(i: int, j: int, size: int) -> list[sp.Expr]:
    values = [sp.Integer(1)]
    for _order in range(size - 1):
        current = values[-1]
        following = (
            x * sp.diff(current, x)
            - y * sp.diff(current, y)
            + (i * x - j * y) * current
        )
        values.append(sp.expand(following))
    return values


def log_wronskian(size: int) -> sp.Expr:
    return log_wronskian_for_pairs(PAIRS[:size])


def log_wronskian_for_pairs(pairs: tuple[tuple[int, int], ...]) -> sp.Expr:
    size = len(pairs)
    columns = [log_derivative_column(i, j, size) for i, j in pairs]
    matrix = sp.Matrix(size, size, lambda row, col: columns[col][row])
    return sp.factor(matrix.det(method="domain-ge"))


def factor_summary(expression: sp.Expr, variables: tuple[sp.Symbol, ...]) -> None:
    coefficient, factors = sp.factor_list(expression)
    print(f"coefficient: {coefficient}")
    for factor, multiplicity in factors:
        polynomial = sp.Poly(factor, *variables)
        coefficients = polynomial.coeffs()
        signs = sorted({sp.sign(coefficient) for coefficient in coefficients})
        print(
            "factor",
            f"multiplicity={multiplicity}",
            f"total_degree={polynomial.total_degree()}",
            f"terms={len(polynomial.terms())}",
            f"coefficient_signs={signs}",
        )
        print(sp.sstr(factor))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("size", type=int, choices=range(1, len(PAIRS) + 1))
    parser.add_argument(
        "--log",
        action="store_true",
        help="use r*d/dr and the variables x=a*r, y=b/r",
    )
    args = parser.parse_args()

    started = time.perf_counter()
    determinant = log_wronskian(args.size) if args.log else scaled_wronskian(args.size)
    print(f"size={args.size} elapsed={time.perf_counter() - started:.3f}s")
    factor_summary(determinant, (x, y) if args.log else (r, a, b))


if __name__ == "__main__":
    main()
