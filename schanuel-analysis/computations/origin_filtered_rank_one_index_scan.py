"""Exact rank-one certificate indices for fixed origin-filtered polynomials."""

from math import comb, factorial, gcd, isqrt

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from origin_filtered_minor_span import origin_kernel


V = sp.symbols("V")
U = V**2 - 1


def fixed_polynomial_matrix(
    additive_degree: int,
    spectral_degree: int,
    origin_order: int,
    nodes: list[tuple[int, int]],
    jet_count: int,
    kernel_coordinates: list[int],
):
    monomials, kernel = origin_kernel(
        additive_degree, spectral_degree, origin_order
    )
    assert len(kernel_coordinates) == kernel.shape[1]
    coefficients = kernel * sp.Matrix(kernel_coordinates)
    row_count = 2 * (additive_degree + 1)
    columns = []
    for m_value, t_value in nodes:
        z_value = m_value * U + t_value * V
        w_value = (2**m_value) * (3**t_value)
        for jet in range(jet_count):
            expression = 0
            for (i, j), coefficient in zip(monomials, coefficients):
                if coefficient == 0:
                    continue
                for lowering in range(min(jet, i) + 1):
                    scalar = (
                        comb(jet, lowering)
                        * factorial(i)
                        // factorial(i - lowering)
                        * j ** (jet - lowering)
                        * w_value**j
                    )
                    expression += coefficient * scalar * z_value ** (i - lowering)
            expression = sp.Poly(sp.expand(expression), V)
            for epsilon in range(2):
                shifted = sp.Poly(expression.as_expr() * V**epsilon, V)
                columns.append(
                    [shifted.coeff_monomial(V**degree) for degree in range(row_count)]
                )
    return sp.Matrix(row_count, len(columns), lambda row, column: columns[column][row])


def determinantal_divisor(matrix: sp.Matrix):
    normal = smith_normal_form(matrix, domain=ZZ)
    diagonal = []
    for index in range(min(normal.rows, normal.cols)):
        value = abs(int(normal[index, index]))
        if value:
            diagonal.append(value)
    divisor = 1
    for value in diagonal:
        divisor *= value
    return len(diagonal), divisor, diagonal


def primitive_pivot_certificate(matrix: sp.Matrix):
    """Return one sparse primitive x with matrix[1:,:] x=0 and row 0 nonzero."""
    boundary = matrix[1:, :]
    _, pivot_columns = boundary.rref()
    pivot_columns = list(pivot_columns)
    boundary_rank = len(pivot_columns)
    assert boundary_rank == boundary.rows
    for extra in range(matrix.cols):
        if extra in pivot_columns:
            continue
        support = pivot_columns + [extra]
        square = matrix[:, support]
        if square.det() == 0:
            continue
        cofactors = []
        for column in range(len(support)):
            minor = boundary[:, support[:column] + support[column + 1 :]]
            cofactors.append((-1) ** column * int(minor.det()))
        common = 0
        for value in cofactors:
            common = gcd(common, abs(value))
        cofactors = [value // common for value in cofactors]
        vector = sp.zeros(matrix.cols, 1)
        for column, value in zip(support, cofactors):
            vector[column] = value
        assert boundary * vector == sp.zeros(boundary.rows, 1)
        produced = int((matrix[0, :] * vector)[0])
        assert produced != 0
        norm_squared = sum(value * value for value in cofactors)
        return {
            "support_size": len(support),
            "max_abs": max(abs(value) for value in cofactors),
            "floor_norm": isqrt(norm_squared),
            "produced_constant": produced,
        }
    raise AssertionError("full row rank should provide an extra column")


def scan(
    additive_degree: int,
    spectral_degree: int,
    origin_order: int,
    nodes: list[tuple[int, int]],
    jet_count: int,
    kernel_coordinates: list[int],
):
    matrix = fixed_polynomial_matrix(
        additive_degree,
        spectral_degree,
        origin_order,
        nodes,
        jet_count,
        kernel_coordinates,
    )
    full_rank, full_divisor, full_smith = determinantal_divisor(matrix)
    boundary_rank, boundary_divisor, boundary_smith = determinantal_divisor(matrix[1:, :])
    expected = 2 * (additive_degree + 1)
    index = None
    if full_rank == expected and boundary_rank == expected - 1:
        assert full_divisor % boundary_divisor == 0
        index = full_divisor // boundary_divisor
    certificate = None
    if full_rank == expected and boundary_rank == expected - 1:
        certificate = primitive_pivot_certificate(matrix)
    result = {
        "A": additive_degree,
        "B": spectral_degree,
        "T": origin_order,
        "nodes": nodes,
        "jets": jet_count,
        "coordinates": kernel_coordinates,
        "full_rank": full_rank,
        "boundary_rank": boundary_rank,
        "constant_index": index,
        "full_largest_smith": full_smith[-1] if full_smith else None,
        "boundary_largest_smith": boundary_smith[-1] if boundary_smith else None,
        "pivot_certificate": certificate,
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    cases = [
        (2, 2, 4, [(1, 1), (2, 1)], 6, [1, 1, 1, 1, 1]),
        (2, 2, 4, [(1, 1), (2, 1)], 6, [1, 2, 3, 5, 7]),
        (3, 1, 4, [(1, 1), (2, 1)], 8, [1, 1, 1, 1]),
        (3, 1, 4, [(1, 1), (2, 1)], 8, [1, 2, 3, 5]),
        (4, 1, 5, [(1, 1), (2, 1)], 10, [1, 1, 1, 1, 1]),
        (4, 1, 5, [(1, 1), (2, 1), (3, 1)], 10, [1, 1, 1, 1, 1]),
    ]
    for case in cases:
        scan(*case)
