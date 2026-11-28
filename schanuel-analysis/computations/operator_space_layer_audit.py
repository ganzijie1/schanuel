"""Audits and rejects the naive unfiltered operator-space mapping cone."""

from __future__ import annotations

import sympy as sp

from degree_filtration_rank_scan import symbolic_matrix


def operator_matrix(additive_bound: int, ratio: int):
    matrix, _, coefficients = symbolic_matrix(
        additive_bound, spectral_base=1, spectral_ratio=ratio
    )
    operators = [
        sp.Matrix(
            [
                [sp.expand(matrix[row, column]).coeff(variable) for variable in coefficients]
                for row in range(matrix.rows)
            ]
        )
        for column in range(matrix.cols)
    ]
    flattened = sp.Matrix.hstack(
        *[operator.reshape(matrix.rows * len(coefficients), 1) for operator in operators]
    )
    return matrix, coefficients, operators, flattened


def run() -> dict[str, int | list[int] | list[bool]]:
    matrix, coefficients, operators, at_two = operator_matrix(2, 2)
    _, _, _, at_three = operator_matrix(2, 3)
    joint_rank = sp.Matrix.hstack(at_two, at_three).rank()
    intersection_dimension = at_two.rank() + at_three.rank() - joint_rank

    lower_inputs = [0, 1, 3, 4]
    top_inputs = [2, 5]
    high_outputs = [
        row
        for row in range(matrix.rows)
        if all(
            operator[row, column] == 0
            for operator in operators
            for column in lower_inputs
        )
    ]
    constrained_coordinates = [
        row * len(coefficients) + column
        for row in range(matrix.rows)
        for column in top_inputs
    ] + [
        row * len(coefficients) + column
        for row in high_outputs
        for column in range(len(coefficients))
    ]
    constraint_kernel = at_two[constrained_coordinates, :].nullspace()
    constrained_images = [at_two * vector for vector in constraint_kernel]
    constrained_rank = (
        sp.Matrix.hstack(*constrained_images).rank() if constrained_images else 0
    )
    return {
        "operator_rank_q2": at_two.rank(),
        "operator_rank_q3": at_three.rank(),
        "joint_rank": joint_rank,
        "intersection_dimension": intersection_dimension,
        "high_output_rows": high_outputs,
        "naive_block_subspace_rank": constrained_rank,
    }


if __name__ == "__main__":
    print(run())
