"""A=1 Plucker charts along the periodic-wall inversion filtration."""

from __future__ import annotations

import sympy as sp

from a1_symbolic_observability_determinant import BASIS_COLUMN_SUBSETS
from adjacent_ideal_span_scan import homogeneous_monomials
from degree_filtration_rank_scan import symbolic_matrix
from periodic_wall_tableau_count import inversion_rank


def coefficient_matrix():
    q = sp.symbols("q")
    matrix, _, variables = symbolic_matrix(
        1, spectral_base=1, spectral_ratio=q
    )
    allowed = []
    ranks = []
    for monomial in homogeneous_monomials(variables, 4):
        polynomial = sp.Poly(monomial, *variables)
        exponents = tuple(polynomial.degree(variable) for variable in variables)
        if exponents[1] + exponents[3] >= 2:
            allowed.append(monomial)
            ranks.append(inversion_rank(exponents))

    rows = []
    for columns in BASIS_COLUMN_SUBSETS:
        minor = sp.Poly(
            sp.expand(matrix[:, columns].det(method="domain-ge")), *variables
        )
        rows.append([minor.coeff_monomial(monomial) for monomial in allowed])
    return q, sp.Matrix(rows), ranks


def selected_chart(
    matrix: sp.Matrix, columns: list[int], specialization: sp.Rational
):
    specialized = matrix.subs(q, specialization)[:, columns]
    _, rows = specialized.T.rref()
    assert len(rows) == len(columns)
    determinant = sp.factor(matrix[list(rows), columns].det(method="domain-ge"))
    return rows, determinant


q = sp.symbols("q")


if __name__ == "__main__":
    q, matrix, ranks = coefficient_matrix()
    first_determinants = {}
    for cutoff in range(max(ranks) + 1):
        columns = [index for index, rank in enumerate(ranks) if rank <= cutoff]
        rows, determinant = selected_chart(matrix, columns, sp.Rational(2))
        first_determinants[cutoff] = determinant
        print(
            f"rho<={cutoff} size={len(columns)} rows={rows} det={determinant}"
        )

    columns = [index for index, rank in enumerate(ranks) if rank <= 3]
    second_rows, second = selected_chart(matrix, columns, sp.Rational(1, 2))
    first = first_determinants[3]
    assert first == q**3 * (q - 1) ** 3 * (2 * q - 1)
    assert second == q**3 * (q - 1) ** 3 * (q**2 - 3 * q + 1)
    assert sp.gcd(2 * q - 1, q**2 - 3 * q + 1) == 1
    print(f"rho<=3 second rows={second_rows} det={second}")
