"""Exact audit of the falling-factorial endpoint quotient kernels."""

import argparse
from math import comb, exp, factorial, prod

import numpy as np
from flint import fmpq, fmpq_mat


def kernel(nodes, degrees):
    return fmpq_mat([
        [fmpq(node**degree, factorial(degree)) for degree in degrees]
        for node in nodes
    ])


def determinant_formula(nodes, degrees):
    # The audited blocks have degrees 0..n-1 or 1..n.
    result = fmpq(1)
    if degrees and degrees[0] == 1:
        for node in nodes:
            result *= node
    for left in range(len(nodes)):
        for right in range(left + 1, len(nodes)):
            result *= nodes[right] - nodes[left]
    for degree in degrees:
        result /= factorial(degree)
    return result


def neville_signs(matrix):
    work = fmpq_mat(matrix)
    size = work.nrows()
    multipliers = []
    for column in range(size - 1):
        for row in range(size - 1, column, -1):
            multiplier = work[row, column] / work[row - 1, column]
            multipliers.append(1 if multiplier > 0 else -1 if multiplier < 0 else 0)
            for target in range(column, size):
                work[row, target] -= multiplier * work[row - 1, target]
    pivots = [work[index, index] for index in range(size)]
    return sorted(set(multipliers)), [1 if x > 0 else -1 if x < 0 else 0 for x in pivots]


def neville_pivot_formula(nodes, degrees, row, column):
    """Solid-minor Neville pivot for consecutive degrees 0.. or 1..."""
    value = fmpq(1, factorial(degrees[column]))
    if degrees[0] == 1:
        value *= nodes[row]
    for previous in range(row - column, row):
        value *= nodes[row] - nodes[previous]
    return value


def check_neville_pivots(matrix, nodes, degrees):
    work = fmpq_mat(matrix)
    for column in range(matrix.ncols()):
        for row in range(column, matrix.nrows()):
            assert work[row, column] == neville_pivot_formula(
                nodes, degrees, row, column
            )
        if column + 1 < matrix.ncols():
            for row in range(matrix.nrows() - 1, column, -1):
                multiplier = work[row, column] / work[row - 1, column]
                for target in range(column, matrix.ncols()):
                    work[row, target] -= multiplier * work[row - 1, target]


def falling_evaluation(size):
    result = fmpq_mat(size, size)
    for value in range(size):
        for degree in range(value + 1):
            result[value, degree] = prod(range(value - degree + 1, value + 1))
    return result


def falling_inverse_formula(size):
    result = fmpq_mat(size, size)
    for degree in range(size):
        for value in range(degree + 1):
            result[degree, value] = fmpq(
                (-1) ** (degree - value) * comb(degree, value),
                factorial(degree),
            )
    return result


def geometric_weight_bound(terms=10):
    """Certified (up to directed floating rounding) analytic tail bounds."""
    c_value = 1.0
    for index in range(1, terms + 1):
        c_value /= 1.0 - 2.0 ** (-index)
    # -log(1-x)<=x/(1-x), summed over the omitted dyadic tail.
    c_value *= exp(2.0 ** (-terms) / (1.0 - 2.0 ** (-(terms + 1))))
    s_value = 0.0
    term = 1.0
    for index in range(terms + 1):
        if index:
            term /= 2**index - 1
        s_value += term
    next_term = term / (2 ** (terms + 1) - 1)
    ratio = 1.0 / (2 ** (terms + 1) - 1)
    s_value += next_term / (1.0 - ratio)
    return c_value, s_value, c_value * s_value


def inverse_checkerboard(matrix):
    inverse = matrix.inv()
    return sorted({
        1 if ((-1) ** (i + j)) * inverse[i, j] > 0
        else -1 if ((-1) ** (i + j)) * inverse[i, j] < 0 else 0
        for i in range(matrix.nrows()) for j in range(matrix.ncols())
    })


def inverse_infinity_norm(matrix):
    inverse = matrix.inv()
    return max(
        sum(abs(inverse[i, j]) for j in range(inverse.ncols()))
        for i in range(inverse.nrows())
    )


def balanced_condition(matrix, iterations=30):
    size = matrix.nrows()
    values = np.array([[float(matrix[i, j]) for j in range(size)]
                       for i in range(size)], dtype=float)
    values /= np.max(np.abs(values))
    for _ in range(iterations):
        rows = np.linalg.norm(values, axis=1)
        values = (1.0 / np.sqrt(rows))[:, None] * values
        columns = np.linalg.norm(values, axis=0)
        values = values * (1.0 / np.sqrt(columns))[None, :]
    singular = np.linalg.svd(values, compute_uv=False)
    return float(singular[0] / singular[-1])


def audit(B):
    first_nodes = [2**mode - 1 for mode in range(1, B)]
    first_degrees = list(range(1, B))
    second_nodes = [2 ** (B + 1 + local) - 1 for local in range(B)]
    second_degrees = list(range(B))
    first = kernel(first_nodes, first_degrees)
    second = kernel(second_nodes, second_degrees)
    assert first.det() == determinant_formula(first_nodes, first_degrees)
    assert second.det() == determinant_formula(second_nodes, second_degrees)
    check_neville_pivots(first, first_nodes, first_degrees)
    check_neville_pivots(second, second_nodes, second_degrees)

    evaluation = falling_evaluation(B + 1)
    evaluation_inverse = falling_inverse_formula(B + 1)
    assert evaluation_inverse == evaluation.inv()
    falling_inverse_norm = inverse_infinity_norm(evaluation)
    assert falling_inverse_norm <= 2

    c_two, s_two, geometric_bound = geometric_weight_bound()

    first_multipliers, first_pivots = neville_signs(first)
    second_multipliers, second_pivots = neville_signs(second)
    result = {
        "B": B,
        "sizes": [B - 1, B],
        "neville_multiplier_signs": [first_multipliers, second_multipliers],
        "neville_pivot_signs": [first_pivots, second_pivots],
        "inverse_checkerboard_signs": [
            inverse_checkerboard(first), inverse_checkerboard(second)
        ],
        "inverse_infinity_norms": [
            float(inverse_infinity_norm(first)),
            float(inverse_infinity_norm(second)),
        ],
        "balanced_conditions": [
            balanced_condition(first), balanced_condition(second)
        ],
        "falling_evaluation_inverse_inf": float(falling_inverse_norm),
        "proved_inverse_inf_bounds": [
            float((B - 1) * np.e * geometric_bound),
            float(np.e * geometric_bound),
        ],
        "q2_bound_constants": [c_two, s_two, geometric_bound],
    }

    if B >= 3:
        previous_second_nodes = [2 ** (B + local) - 1 for local in range(B - 1)]
        previous = kernel(previous_second_nodes, range(B - 1))
        affine = fmpq_mat(B - 1, B - 1)
        for row in range(B - 1):
            for column in range(row, B - 1):
                affine[row, column] = fmpq(2**row, factorial(column - row))
        leading = fmpq_mat([
            [second[i, j] for j in range(B - 1)] for i in range(B - 1)
        ])
        assert leading == previous * affine
        result["second_affine_recurrence"] = True

    print(result, flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-b", type=int, default=8)
    args = parser.parse_args()
    for value in range(2, args.max_b + 1):
        audit(value)
