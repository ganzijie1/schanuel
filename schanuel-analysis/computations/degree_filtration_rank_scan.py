"""Exact rank strata for the quadratic-curve symbolic Macaulay family."""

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


def symbolic_matrix(
    additive_bound: int,
    node_count: int = 3,
    jet_count: int | None = None,
    spectral_bound: int = 1,
    spectral_base=3,
    spectral_ratio=2,
) -> tuple[sp.Matrix, sp.Matrix, tuple]:
    width = additive_bound + 1
    coefficients = sp.symbols(f"a0:{(spectral_bound + 1) * width}")
    polynomial = sum(
        coefficients[j * width + i] * Z**i * W**j
        for j in range(spectral_bound + 1)
        for i in range(width)
    )
    if jet_count is None:
        jet_count = additive_bound + 1
    derivatives = [polynomial]
    for _ in range(jet_count - 1):
        derivatives.append(sp.expand(invariant_derivative(derivatives[-1])))
    generators = [
        reduce_curve(
            derivatives[k].subs(
                {Z: node * U + V, W: spectral_base * spectral_ratio**node}
            )
        )
        for node in range(node_count)
        for k in range(jet_count)
    ]
    columns = []
    monomials = set()
    for generator in generators:
        for multiplier in (1, V):
            data = dict(reduce_curve(generator.as_expr() * multiplier).terms())
            columns.append(data)
            monomials.update(data)
    ordered = sorted(monomials, key=lambda item: (sum(item), item[1], item[0]))
    matrix = sp.Matrix(
        [[column.get(monomial, 0) for column in columns] for monomial in ordered]
    )
    constant = ordered.index((0, 0))
    nonconstant = matrix[
        [row for row in range(matrix.rows) if row != constant], :
    ]
    return matrix, nonconstant, coefficients


def run(max_additive_bound: int = 5) -> None:
    for additive_bound in range(1, max_additive_bound + 1):
        matrix, nonconstant, coefficients = symbolic_matrix(additive_bound)
        width = additive_bound + 1
        strata = []
        for actual_degree in range(additive_bound + 1):
            substitution = {coefficient: 0 for coefficient in coefficients}
            substitution[coefficients[actual_degree]] = 1
            full_rank = matrix.subs(substitution).rank()
            boundary_rank = nonconstant.subs(substitution).rank()
            assert full_rank == 2 * (actual_degree + 1)
            assert boundary_rank == 2 * actual_degree + 1
            strata.append((actual_degree, full_rank, boundary_rank))

            substitution = {coefficient: 0 for coefficient in coefficients}
            substitution[coefficients[width + actual_degree]] = 1
            assert matrix.subs(substitution).rank() == full_rank
            assert nonconstant.subs(substitution).rank() == boundary_rank
        print(
            f"A={additive_bound} shape={matrix.shape} "
            f"degree/rankM/rankB={strata}"
        )


if __name__ == "__main__":
    run()
