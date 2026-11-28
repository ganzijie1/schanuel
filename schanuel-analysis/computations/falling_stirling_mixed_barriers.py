"""Barriers to naive degenerations of the falling-Stirling mixed map."""

from __future__ import annotations

from itertools import combinations
from math import factorial

import sympy as sp

from adjacent_ideal_span_scan import homogeneous_monomials
from degree_filtration_rank_scan import symbolic_matrix
from falling_stirling_additive_symbol import forward_operators, lift_jet_operator


def first_derivative_limit(additive_bound: int, ratio: int = 2):
    n = additive_bound + 1
    V = sp.symbols("V")
    p = sp.symbols(f"p0:{n}")
    r = sp.symbols(f"r0:{n}")
    columns = []
    for node in range(3):
        phi = node * (V**2 - 1) + V
        scale = ratio**node
        for jet in range(n):
            if jet == 0:
                response = sum(
                    (p[level] + scale * r[level]) * phi**level
                    for level in range(n)
                )
            elif jet == 1:
                response = sum(
                    scale * r[level] * phi**level for level in range(n)
                )
            else:
                p_factor = (-1) ** (jet - 1) * factorial(jet - 1)
                r_factor = (-1) ** (jet - 2) * factorial(jet - 2)
                response = sum(
                    level
                    * (p_factor * p[level] + scale * r_factor * r[level])
                    * phi ** (level - 1)
                    for level in range(1, n)
                )
            for epsilon in range(2):
                polynomial = sp.Poly(sp.expand(V**epsilon * response), V)
                columns.append(
                    [
                        polynomial.coeff_monomial(V**degree)
                        for degree in range(2 * n)
                    ]
                )
    return sp.Matrix.hstack(*(sp.Matrix(column) for column in columns)), p + r


def allowed_monomials(additive_bound: int, variables):
    n = additive_bound + 1
    result = []
    for monomial in homogeneous_monomials(variables, 2 * n):
        exponents = [
            sp.Poly(monomial, *variables).degree(variable) for variable in variables
        ]
        if all(
            sum(exponents[degree + 1 : n])
            + sum(exponents[n + degree + 1 :])
            >= 2 * (additive_bound - degree)
            for degree in range(additive_bound)
        ):
            result.append(monomial)
    return result


def first_limit_rank() -> tuple[int, int]:
    matrix, variables = first_derivative_limit(1)
    monomials = allowed_monomials(1, variables)
    rows = []
    for columns in combinations(range(matrix.cols), matrix.rows):
        minor = sp.Poly(
            sp.expand(matrix[:, columns].det(method="domain-ge")), *variables
        )
        rows.append([minor.coeff_monomial(monomial) for monomial in monomials])
    return sp.Matrix(rows).rank(), len(monomials)


def is_reorientable(additive_bound: int) -> bool:
    matrix, _, variables = symbolic_matrix(
        additive_bound, spectral_base=1, spectral_ratio=2
    )
    _, _, falling = forward_operators(additive_bound + 1)
    transformed = matrix * lift_jet_operator(additive_bound + 1, falling)
    transformed = transformed.subs(
        {variable: index + 1 for index, variable in enumerate(variables)}
    )
    equation_pivots: dict[int, tuple[int, int]] = {}
    global_sign = transformed.cols
    for columns in combinations(range(transformed.cols), transformed.rows):
        determinant = int(
            transformed[:, columns].det(method="domain-ge")
        )
        if determinant == 0:
            continue
        mask = 1 << global_sign
        for column in columns:
            mask ^= 1 << column
        right = int(determinant < 0)
        while mask:
            pivot = mask.bit_length() - 1
            if pivot not in equation_pivots:
                equation_pivots[pivot] = (mask, right)
                break
            previous_mask, previous_right = equation_pivots[pivot]
            mask ^= previous_mask
            right ^= previous_right
        if mask == 0 and right:
            return False
    return True


if __name__ == "__main__":
    rank, target = first_limit_rank()
    assert (rank, target) == (12, 22)
    print(f"A=1 first-derivative degeneration rank={rank}/{target}")
    for bound in (1, 2):
        result = is_reorientable(bound)
        assert not result
        print(f"A={bound} falling-Stirling positive specialization reorientable={result}")
