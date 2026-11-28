"""DVR orders of adjacent determinantal ideals along degree strata."""

from __future__ import annotations

from flint import fmpz_mat

from degree_filtration_rank_scan import symbolic_matrix


def truncated_cokernel_length(
    coefficients: list[list[list[int]]], truncation: int
) -> int:
    row_count = len(coefficients[0])
    column_count = len(coefficients[0][0])
    block = [[0] * (column_count * truncation) for _ in range(row_count * truncation)]
    for output_order in range(truncation):
        for coefficient_order, coefficient in enumerate(coefficients):
            input_order = output_order - coefficient_order
            if input_order < 0:
                continue
            for row in range(row_count):
                for column in range(column_count):
                    block[output_order * row_count + row][
                        input_order * column_count + column
                    ] = coefficient[row][column]
    matrix = fmpz_mat(block)
    return row_count * truncation - matrix.rank()


def determinantal_order(coefficients, max_truncation: int = 30) -> int:
    previous = None
    stable_count = 0
    for truncation in range(1, max_truncation + 1):
        length = truncated_cokernel_length(coefficients, truncation)
        if length == previous:
            stable_count += 1
            if stable_count >= 2:
                return length
        else:
            stable_count = 0
        previous = length
    raise ArithmeticError("truncated cokernel length did not stabilize")


def coefficient_matrix(matrix, coefficient) -> list[list[int]]:
    return [
        [int(matrix[row, column].coeff(coefficient)) for column in range(matrix.cols)]
        for row in range(matrix.rows)
    ]


def add_scaled(target, source, scalar: int) -> None:
    for row in range(len(target)):
        for column in range(len(target[0])):
            target[row][column] += scalar * source[row][column]


def zero_like(matrix) -> list[list[int]]:
    return [[0] * matrix.cols for _ in range(matrix.rows)]


def stratum_orders(additive_bound: int, actual_degree: int) -> dict[str, int]:
    matrix, _, coefficients = symbolic_matrix(additive_bound)
    width = additive_bound + 1
    pieces = [coefficient_matrix(matrix, coefficient) for coefficient in coefficients]
    constant = zero_like(matrix)
    linear = zero_like(matrix)
    for spectral_degree in range(2):
        for additive_degree in range(width):
            slot = spectral_degree * width + additive_degree
            scalar = (spectral_degree + 1) * (additive_degree + 1)
            if additive_degree <= actual_degree:
                add_scaled(constant, pieces[slot], scalar)
            else:
                add_scaled(linear, pieces[slot], scalar)
    full_order = determinantal_order([constant, linear])
    boundary_order = determinantal_order([constant[1:], linear[1:]])
    return {
        "A": additive_bound,
        "d": actual_degree,
        "order_M": full_order,
        "order_B": boundary_order,
        "adjacent_defect": full_order - boundary_order,
    }


def weighted_orders(additive_bound: int, weights: list[int]) -> dict[str, int]:
    matrix, _, coefficients = symbolic_matrix(additive_bound)
    if len(weights) != len(coefficients):
        raise ValueError("one weight is required for every coefficient")
    pieces = [coefficient_matrix(matrix, coefficient) for coefficient in coefficients]
    maximum = max(weights)
    polynomial_matrix = [zero_like(matrix) for _ in range(maximum + 1)]
    for weight, piece in zip(weights, pieces):
        add_scaled(polynomial_matrix[weight], piece, 1)
    full_order = determinantal_order(polynomial_matrix)
    boundary_order = determinantal_order(
        [coefficient[1:] for coefficient in polynomial_matrix]
    )
    return {
        "order_M": full_order,
        "order_B": boundary_order,
        "adjacent_defect": full_order - boundary_order,
    }


if __name__ == "__main__":
    for bound in range(1, 7):
        for degree in range(bound):
            print(stratum_orders(bound, degree))
