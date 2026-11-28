"""First-order liftability of certificate directions across degree strata."""

from __future__ import annotations

from flint import fmpz_mat

from degree_filtration_rank_scan import symbolic_matrix


def integer_matrix(matrix) -> fmpz_mat:
    return fmpz_mat(
        [[int(matrix[row, column]) for column in range(matrix.cols)]
         for row in range(matrix.rows)]
    )


def scan(
    additive_bound: int,
    actual_degree: int,
    node_count: int = 3,
    jet_count: int | None = None,
) -> dict[str, object]:
    matrix, boundary, coefficients = symbolic_matrix(
        additive_bound, node_count=node_count, jet_count=jet_count
    )
    if jet_count is None:
        jet_count = additive_bound + 1
    width = additive_bound + 1
    coefficient_matrices = [
        matrix.applyfunc(lambda entry: entry.coeff(coefficient))
        for coefficient in coefficients
    ]
    values = [0] * len(coefficients)
    for spectral_degree in range(2):
        for additive_degree in range(actual_degree + 1):
            values[spectral_degree * width + additive_degree] = (
                (spectral_degree + 1) * (additive_degree + 1)
            )
    specialized = sum(
        (value * item for value, item in zip(values, coefficient_matrices)),
        matrix.zeros(*matrix.shape),
    )
    constant = specialized[0, :]
    boundary_specialized = specialized[1:, :]
    normal_slots = [
        spectral_degree * width + additive_degree
        for spectral_degree in range(2)
        for additive_degree in range(actual_degree + 1, additive_bound + 1)
    ]

    column_count = matrix.cols
    row_count = boundary.rows
    unknown_count = column_count * (1 + len(normal_slots))
    rows = []
    for normal_index, slot in enumerate(normal_slots):
        normal_boundary = coefficient_matrices[slot][1:, :]
        for row in range(row_count):
            values_row = [0] * unknown_count
            for column in range(column_count):
                values_row[column] = int(normal_boundary[row, column])
                values_row[
                    column_count * (normal_index + 1) + column
                ] = int(boundary_specialized[row, column])
            rows.append(values_row)
    constraints = fmpz_mat(rows)
    functional = [0] * unknown_count
    for column in range(column_count):
        functional[column] = int(constant[column])
    augmented = fmpz_mat(rows + [functional])
    rank = constraints.rank()
    augmented_rank = augmented.rank()
    return {
        "A": additive_bound,
        "d": actual_degree,
        "nodes": node_count,
        "jets": jet_count,
        "boundary_rank": integer_matrix(boundary_specialized).rank(),
        "normal_directions": len(normal_slots),
        "constraint_shape": (constraints.nrows(), constraints.ncols()),
        "constraint_rank": rank,
        "certificate_lifts_to_first_order": augmented_rank > rank,
    }


if __name__ == "__main__":
    for bound in range(1, 6):
        for degree in range(bound):
            print(scan(bound, degree))
