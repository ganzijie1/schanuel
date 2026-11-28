"""Exact common-operator form of the quadratic-curve orbit pencil."""

from __future__ import annotations

from math import factorial

import sympy as sp

from degree_filtration_rank_scan import symbolic_matrix


def right_operators(n: int, q) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix]:
    """Return jet lowering K, node number M, and B=q^M exp(K)."""
    size = 6 * n
    lowering = sp.zeros(size)
    node_number = sp.zeros(size)
    spectral = sp.zeros(size)
    for node in range(3):
        for jet in range(n):
            for epsilon in range(2):
                column = (node * n + jet) * 2 + epsilon
                node_number[column, column] = node
                if jet:
                    row = (node * n + jet - 1) * 2 + epsilon
                    lowering[row, column] = jet
                for lower_jet in range(jet + 1):
                    row = (node * n + lower_jet) * 2 + epsilon
                    spectral[row, column] = (
                        q**node * sp.binomial(jet, lower_jet)
                    )
    return lowering, node_number, spectral


def left_multiplication(n: int) -> tuple[sp.Matrix, sp.Matrix]:
    """Multiplication by V and U=V^2-1 on Z[V]_<2n, where defined."""
    size = 2 * n
    by_v = sp.zeros(size)
    by_u = sp.zeros(size)
    for degree in range(size):
        if degree + 1 < size:
            by_v[degree + 1, degree] = 1
        by_u[degree, degree] = -1
        if degree + 2 < size:
            by_u[degree + 2, degree] = 1
    return by_v, by_u


def additive_matrices(n: int) -> list[sp.Matrix]:
    """Coefficient matrices for p_i in the monomial output basis."""
    matrices = []
    V = sp.symbols("V")
    for additive_level in range(n):
        matrix = sp.zeros(2 * n, 6 * n)
        for node in range(3):
            phi = node * (V**2 - 1) + V
            for jet in range(n):
                if jet > additive_level:
                    continue
                response = (
                    factorial(additive_level)
                    // factorial(additive_level - jet)
                    * phi ** (additive_level - jet)
                )
                for epsilon in range(2):
                    polynomial = sp.Poly(sp.expand(V**epsilon * response), V)
                    column = (node * n + jet) * 2 + epsilon
                    for (degree,), coefficient in polynomial.terms():
                        matrix[degree, column] = coefficient
        matrices.append(matrix)
    return matrices


def verify(max_additive_bound: int = 5) -> None:
    q = sp.symbols("q")
    for additive_bound in range(max_additive_bound + 1):
        n = additive_bound + 1
        lowering, node_number, spectral = right_operators(n, q)
        by_v, by_u = left_multiplication(n)
        additive = additive_matrices(n)

        exponential = sum(
            ((lowering**power) / factorial(power) for power in range(n)),
            sp.zeros(6 * n),
        )
        q_to_node = sp.diag(*[q ** node_number[i, i] for i in range(6 * n)])
        assert spectral == q_to_node * exponential
        inverse = sp.zeros(6 * n)
        for node in range(3):
            for jet in range(n):
                for lower_jet in range(jet + 1):
                    for epsilon in range(2):
                        row = (node * n + lower_jet) * 2 + epsilon
                        column = (node * n + jet) * 2 + epsilon
                        inverse[row, column] = (
                            q ** (-node)
                            * (-1) ** (jet - lower_jet)
                            * sp.binomial(jet, lower_jet)
                        )
        assert spectral * inverse == sp.eye(6 * n)

        for level in range(1, n):
            previous = additive[level - 1]
            assert additive[level] == (
                by_v * previous
                + by_u * previous * node_number
                + previous * lowering
            )

        # Verify the common spectral operator against the original curve model.
        pencil, _, variables = symbolic_matrix(
            additive_bound, spectral_base=1, spectral_ratio=q
        )
        for level in range(n):
            p_part = pencil.applyfunc(
                lambda entry: sp.expand(entry).coeff(variables[level])
            )
            r_part = pencil.applyfunc(
                lambda entry: sp.expand(entry).coeff(variables[n + level])
            )
            assert all(sp.expand(entry) == 0 for entry in r_part - p_part * spectral)

        assert sp.det(spectral) == q ** (6 * n)
        print(f"A={additive_bound}: recurrence and common operator verified")


if __name__ == "__main__":
    verify()
