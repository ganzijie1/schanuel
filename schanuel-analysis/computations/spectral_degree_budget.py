"""Checks the spectral-degree budget for orbit-minor coefficient maps."""

from __future__ import annotations

from itertools import combinations

import sympy as sp

from degree_filtration_rank_scan import symbolic_matrix


def entry_degree_bound(additive_bound: int, spectral_bound: int = 1) -> int:
    row_count = 2 * (additive_bound + 1)
    return 2 * spectral_bound * row_count


def exact_max_minor_coefficient_degree(additive_bound: int) -> int:
    q = sp.symbols("q")
    matrix, _, variables = symbolic_matrix(
        additive_bound, spectral_base=1, spectral_ratio=q
    )
    maximum = 0
    for columns in combinations(range(matrix.cols), matrix.rows):
        minor = sp.Poly(matrix[:, columns].det(method="domain-ge"), *variables)
        for coefficient in minor.coeffs():
            maximum = max(maximum, sp.Poly(coefficient, q).degree())
    return maximum


def exact_max_entry_degree(additive_bound: int) -> int:
    q = sp.symbols("q")
    matrix, _, variables = symbolic_matrix(
        additive_bound, spectral_base=1, spectral_ratio=q
    )
    maximum = 0
    for entry in matrix:
        for variable in variables:
            coefficient = sp.expand(entry).coeff(variable)
            maximum = max(maximum, sp.Poly(coefficient, q).degree())
    return maximum


if __name__ == "__main__":
    for bound in range(7):
        exact_entry = exact_max_entry_degree(bound)
        assert exact_entry <= 2
        print(f"A={bound} exact orbit-entry degree={exact_entry}")
    for bound in range(2):
        exact = exact_max_minor_coefficient_degree(bound)
        budget = entry_degree_bound(bound)
        assert exact <= budget
        print(f"A={bound} exact coefficient degree={exact}, budget={budget}")
