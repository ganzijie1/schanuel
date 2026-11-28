"""Symbolic three-node Plucker observability determinant at A=1."""

from __future__ import annotations

import sympy as sp

from structured_curve_bezout_experiment import (
    U,
    V,
    W,
    Z,
    invariant_derivative,
    reduce_curve,
)


BASIS_COLUMN_SUBSETS = [
    (0, 1, 2, 5), (0, 1, 2, 7), (0, 1, 3, 5), (0, 1, 3, 7),
    (0, 1, 4, 5), (0, 1, 4, 7), (0, 1, 5, 6), (0, 1, 5, 7),
    (0, 1, 5, 8), (0, 1, 5, 9), (0, 1, 5, 10), (0, 1, 5, 11),
    (0, 1, 6, 7), (0, 2, 3, 5), (0, 3, 4, 5), (0, 3, 5, 6),
    (0, 3, 5, 7), (1, 2, 3, 5), (1, 2, 3, 7), (2, 3, 4, 5),
    (2, 3, 5, 6), (2, 3, 5, 7),
]


def symbolic_determinant() -> sp.Expr:
    q = sp.symbols("q")
    coefficients = sp.symbols("a0:4")
    polynomial = (
        coefficients[0] + coefficients[1] * Z
        + W * (coefficients[2] + coefficients[3] * Z)
    )
    derivative = sp.expand(invariant_derivative(polynomial))
    columns = []
    monomials = set()
    for node in range(3):
        for jet in (polynomial, derivative):
            specialized = reduce_curve(
                jet.subs({Z: node * U + V, W: q**node})
            )
            for multiplier in (1, V):
                data = dict(
                    reduce_curve(specialized.as_expr() * multiplier).terms()
                )
                columns.append(data)
                monomials.update(data)
    ordered = sorted(monomials, key=lambda item: (sum(item), item[1], item[0]))
    matrix = sp.Matrix(
        [[column.get(monomial, 0) for column in columns] for monomial in ordered]
    )

    allowed = []
    for e0 in range(5):
        for e1 in range(5 - e0):
            for e2 in range(5 - e0 - e1):
                e3 = 4 - e0 - e1 - e2
                if e1 + e3 >= 2:
                    allowed.append(
                        coefficients[0] ** e0 * coefficients[1] ** e1
                        * coefficients[2] ** e2 * coefficients[3] ** e3
                    )

    coefficient_rows = []
    for column_subset in BASIS_COLUMN_SUBSETS:
        minor = sp.Poly(
            sp.expand(matrix[:, column_subset].det(method="domain-ge")),
            *coefficients,
        )
        coefficient_rows.append(
            [minor.coeff_monomial(monomial) for monomial in allowed]
        )
    determinant = sp.factor(
        sp.Matrix(coefficient_rows).det(method="domain-ge")
    )
    assert determinant == -(q**8) * (q - 1) ** 25
    return determinant


if __name__ == "__main__":
    print(symbolic_determinant())
