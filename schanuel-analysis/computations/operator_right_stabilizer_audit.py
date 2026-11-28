"""Computes the right stabilizer of the orbit-column operator space."""

from __future__ import annotations

import sympy as sp

from degree_filtration_rank_scan import symbolic_matrix


def right_stabilizer(additive_bound: int, ratio: int = 2) -> list[sp.Matrix]:
    matrix, _, variables = symbolic_matrix(
        additive_bound, spectral_base=1, spectral_ratio=ratio
    )
    input_dimension = len(variables)
    output_dimension = matrix.rows
    operators = [
        sp.Matrix(
            [
                [sp.expand(matrix[row, column]).coeff(variable) for variable in variables]
                for row in range(output_dimension)
            ]
        )
        for column in range(matrix.cols)
    ]
    flattened = sp.Matrix.hstack(
        *[
            operator.reshape(output_dimension * input_dimension, 1)
            for operator in operators
        ]
    )
    operator_basis = [
        vector.reshape(output_dimension, input_dimension)
        for vector in flattened.columnspace()
    ]
    annihilator = flattened.T.nullspace()
    equations_matrix = (
        sp.Matrix.hstack(*annihilator).T
        if annihilator
        else sp.zeros(0, output_dimension * input_dimension)
    )

    unknowns = sp.symbols(f"z0:{input_dimension**2}")
    candidate = sp.Matrix(input_dimension, input_dimension, unknowns)
    equations = []
    for operator in operator_basis:
        equations.extend(
            list(
                equations_matrix
                * (operator * candidate).reshape(
                    output_dimension * input_dimension, 1
                )
            )
        )
    coefficient_matrix, _ = sp.linear_eq_to_matrix(equations, unknowns)
    return [
        sp.Matrix(input_dimension, input_dimension, list(vector))
        for vector in coefficient_matrix.nullspace()
    ]


if __name__ == "__main__":
    for bound in (1, 2, 3):
        stabilizer = right_stabilizer(bound)
        print(f"A={bound} right-stabilizer dimension={len(stabilizer)}")
