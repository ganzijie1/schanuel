"""Exact degree-span test for the adjacent determinantal ideal identity."""

from __future__ import annotations

from itertools import combinations

import sympy as sp
from sympy.polys.matrices import DomainMatrix

from degree_filtration_rank_scan import symbolic_matrix


def homogeneous_monomials(variables: tuple, degree: int) -> list[sp.Expr]:
    result = []

    def visit(slot: int, remaining: int, exponents: list[int]) -> None:
        if slot == len(variables) - 1:
            powers = exponents + [remaining]
            result.append(
                sp.prod(variable**power for variable, power in zip(variables, powers))
            )
            return
        for power in range(remaining + 1):
            visit(slot + 1, remaining - power, exponents + [power])

    visit(0, degree, [])
    return result


def nonzero_maximal_minors(matrix: sp.Matrix) -> list[sp.Expr]:
    row_count = matrix.rows
    result = []
    for columns in combinations(range(matrix.cols), row_count):
        determinant = sp.expand(matrix[:, columns].det(method="domain-ge"))
        if determinant != 0:
            result.append(determinant)
    return result


def coefficient_rows(
    polynomials: list[sp.Expr], variables: tuple, monomials: list[sp.Expr]
) -> list[list[sp.Expr]]:
    return [
        [sp.Poly(polynomial, *variables).coeff_monomial(monomial) for monomial in monomials]
        for polynomial in polynomials
    ]


def exact_a1_span_identity(node_count: int = 3) -> dict[str, int | bool]:
    full, boundary, variables = symbolic_matrix(1, node_count=node_count)
    full_minors = nonzero_maximal_minors(full)
    boundary_minors = nonzero_maximal_minors(boundary)
    degree = full.rows
    monomials = homogeneous_monomials(variables, degree)

    full_rows = coefficient_rows(full_minors, variables, monomials)
    product_rows = coefficient_rows(
        [variable * minor for minor in boundary_minors for variable in variables],
        variables,
        monomials,
    )
    full_rank = DomainMatrix.from_list_sympy(
        len(full_rows), len(monomials), full_rows
    ).rank()
    product_rank = DomainMatrix.from_list_sympy(
        len(product_rows), len(monomials), product_rows
    ).rank()
    joint_rank = DomainMatrix.from_list_sympy(
        len(full_rows) + len(product_rows),
        len(monomials),
        full_rows + product_rows,
    ).rank()
    return {
        "node_count": node_count,
        "full_nonzero_minors": len(full_minors),
        "boundary_nonzero_minors": len(boundary_minors),
        "ambient_dimension": len(monomials),
        "full_span_rank": full_rank,
        "maximal_ideal_times_boundary_span_rank": product_rank,
        "joint_span_rank": joint_rank,
        "equal": full_rank == product_rank == joint_rank,
    }


if __name__ == "__main__":
    for nodes in (1, 2, 3):
        print(exact_a1_span_identity(nodes))
