"""MILP scan of shortest rank-one curve certificates in max norm."""

from __future__ import annotations

from itertools import islice
from fractions import Fraction
from random import Random

import numpy as np
import sympy as sp
from flint import fmpz_mat
from scipy.optimize import Bounds, LinearConstraint, milp

from curve_certificate_comparison import quotient_data
from rank_one_bad_prime_scan import orbit_family, primitive_polynomials
from structured_curve_bezout_experiment import integer_system


def shortest_index_certificate(
    matrix: sp.Matrix, constant_row: int, target_constant: int
) -> int | None:
    rows, columns = matrix.shape
    target = np.zeros(rows)
    target[constant_row] = target_constant
    coefficient_matrix = np.array(matrix.tolist(), dtype=float)

    equality = np.hstack([coefficient_matrix, np.zeros((rows, 1))])
    inequalities = np.zeros((2 * columns, columns + 1))
    for index in range(columns):
        inequalities[2 * index, index] = 1
        inequalities[2 * index, -1] = -1
        inequalities[2 * index + 1, index] = -1
        inequalities[2 * index + 1, -1] = -1

    result = milp(
        np.r_[np.zeros(columns), 1.0],
        integrality=np.ones(columns + 1),
        bounds=Bounds(
            np.r_[np.full(columns, -np.inf), 0.0],
            np.full(columns + 1, np.inf),
        ),
        constraints=(
            LinearConstraint(equality, target, target),
            LinearConstraint(
                inequalities, -np.inf, np.zeros(2 * columns)
            ),
        ),
        options={"time_limit": 5.0},
    )
    if result.success:
        vector = sp.Matrix([int(round(value)) for value in result.x[:-1]])
    else:
        vector = bounded_feasible_certificate(matrix, constant_row, target_constant)
        if vector is None:
            vector = hnf_certificate(matrix, constant_row, target_constant)
    expected = sp.zeros(rows, 1)
    expected[constant_row] = target_constant
    assert matrix * vector == expected
    return max(abs(int(value)) for value in vector)


def hnf_certificate(
    matrix: sp.Matrix, constant_row: int, target_constant: int
) -> sp.Matrix:
    transposed = fmpz_mat(
        [[int(matrix[row, column]) for row in range(matrix.rows)]
         for column in range(matrix.cols)]
    )
    hnf, transform = transposed.hnf(transform=True)
    rank = transposed.rank()
    assert rank == matrix.rows
    basis = fmpz_mat(
        rank,
        rank,
        [hnf[row, column] for row in range(rank) for column in range(rank)],
    )
    target = fmpz_mat(
        rank,
        1,
        [target_constant if row == constant_row else 0 for row in range(rank)],
    )
    rational_coefficients = basis.transpose().solve(target)
    assert all(
        rational_coefficients[row, 0].denominator == 1 for row in range(rank)
    )
    coefficients = fmpz_mat(
        rank,
        1,
        [int(rational_coefficients[row, 0]) for row in range(rank)],
    )
    padded = fmpz_mat(
        transposed.nrows(),
        1,
        [coefficients[row, 0] if row < rank else 0
         for row in range(transposed.nrows())],
    )
    solution = transform.transpose() * padded
    particular = [int(solution[row, 0]) for row in range(solution.nrows())]
    kernel = fmpz_mat(
        transposed.nrows() - rank,
        transposed.nrows(),
        [
            transform[row, column]
            for row in range(rank, transposed.nrows())
            for column in range(transposed.nrows())
        ],
    ).lll()
    reduced = babai_reduce(
        particular,
        [
            [int(kernel[row, column]) for column in range(kernel.ncols())]
            for row in range(kernel.nrows())
        ],
    )
    return sp.Matrix(reduced)


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def nearest_integer(value: Fraction) -> int:
    quotient, remainder = divmod(value.numerator, value.denominator)
    return quotient + int(2 * remainder >= value.denominator)


def babai_reduce(particular: list[int], basis: list[list[int]]) -> list[int]:
    orthogonal: list[list[Fraction]] = []
    for row in basis:
        vector = [Fraction(value) for value in row]
        for previous in orthogonal:
            coefficient = dot(row, previous) / dot(previous, previous)
            vector = [
                value - coefficient * old
                for value, old in zip(vector, previous)
            ]
        orthogonal.append(vector)

    target = [Fraction(-value) for value in particular]
    lattice_vector = [0 for _ in particular]
    residual = target[:]
    for row, ortho in reversed(list(zip(basis, orthogonal))):
        coefficient = nearest_integer(dot(residual, ortho) / dot(ortho, ortho))
        lattice_vector = [
            value + coefficient * old
            for value, old in zip(lattice_vector, row)
        ]
        residual = [
            value - coefficient * old for value, old in zip(residual, row)
        ]
    return [
        value + correction for value, correction in zip(particular, lattice_vector)
    ]


def bounded_feasible_certificate(
    matrix: sp.Matrix, constant_row: int, target_constant: int
) -> sp.Matrix | None:
    target = np.zeros(matrix.rows)
    target[constant_row] = target_constant
    equality = LinearConstraint(
        np.array(matrix.tolist(), dtype=float), target, target
    )
    for bound in (1, 2, 4, 8, 16, 32, 64, 128, 256):
        result = milp(
            np.zeros(matrix.cols),
            integrality=np.ones(matrix.cols),
            bounds=Bounds(
                np.full(matrix.cols, -bound), np.full(matrix.cols, bound)
            ),
            constraints=equality,
            options={"time_limit": 2.0},
        )
        if not result.success:
            continue
        vector = sp.Matrix([int(round(value)) for value in result.x])
        expected = sp.zeros(matrix.rows, 1)
        expected[constant_row] = target_constant
        if matrix * vector == expected:
            return vector
    return None


def scan(additive_degree: int, limit: int | None) -> None:
    polynomials = primitive_polynomials(additive_degree)
    if limit is not None:
        polynomials = islice(polynomials, limit)
    worst = (-1, None, None)
    checked = 0
    for polynomial in polynomials:
        family = orbit_family(
            polynomial,
            max_node=2,
            jet_count=additive_degree + 1,
            initial=3,
            ratio=2,
        )
        matrix, constant_row = integer_system(family, 0)
        data = quotient_data(matrix, constant_row)
        assert data is not None
        index = int(data["constant_index"])
        norm = shortest_index_certificate(matrix, constant_row, index)
        if norm is None:
            raise RuntimeError(
                f"MILP did not certify A={additive_degree}, index={index}, "
                f"P={polynomial}"
            )
        checked += 1
        if norm > worst[0]:
            worst = (norm, polynomial, index)
    print(
        f"A={additive_degree} checked={checked}: max-certified-linf={worst[0]} "
        f"index={worst[2]} witness={worst[1]}"
    )


def fibonacci_height_scan() -> None:
    fibonacci = [0, 1]
    for _ in range(2, 18):
        fibonacci.append(fibonacci[-1] + fibonacci[-2])
    for index in (6, 9, 12, 15):
        coefficients = [fibonacci[index - offset] for offset in range(4)]
        polynomial = (
            coefficients[0]
            + coefficients[1] * sp.Symbol("Z")
            + coefficients[2] * sp.Symbol("W")
            + coefficients[3] * sp.Symbol("Z") * sp.Symbol("W")
        )
        family = orbit_family(polynomial, 2, 2, 3, 2)
        matrix, constant_row = integer_system(family, 0)
        data = quotient_data(matrix, constant_row)
        assert data is not None
        vector = hnf_certificate(matrix, constant_row, int(data["constant_index"]))
        expected = sp.zeros(matrix.rows, 1)
        expected[constant_row] = int(data["constant_index"])
        assert matrix * vector == expected
        certificate = max(abs(int(value)) for value in vector)
        print(
            f"A=1 Fibonacci H={max(coefficients)}: "
            f"index={data['constant_index']} certified-linf={certificate} "
            f"logcovol={0.5 * float(sp.log(data['covolume_squared'])):.6f}"
        )


def random_height_scan() -> None:
    rng = Random(20261125)
    Z_symbol, W_symbol = sp.symbols("Z W")
    monomials = (1, Z_symbol, W_symbol, Z_symbol * W_symbol)
    for height in (10, 100, 1000):
        worst = (0, None)
        checked = 0
        while checked < 100:
            coefficients = [rng.randint(-height, height) for _ in monomials]
            if sp.gcd_list(coefficients) not in (1, -1):
                continue
            polynomial = sum(
                value * monomial
                for value, monomial in zip(coefficients, monomials)
            )
            family = orbit_family(polynomial, 2, 2, 3, 2)
            matrix, constant_row = integer_system(family, 0)
            data = quotient_data(matrix, constant_row)
            assert data is not None
            vector = hnf_certificate(
                matrix, constant_row, int(data["constant_index"])
            )
            expected = sp.zeros(matrix.rows, 1)
            expected[constant_row] = int(data["constant_index"])
            assert matrix * vector == expected
            norm = max(abs(int(value)) for value in vector)
            if norm > worst[0]:
                worst = (norm, polynomial)
            checked += 1
        print(
            f"A=1 random H={height} checked={checked}: "
            f"max-certified-linf={worst[0]} witness={worst[1]}"
        )


def random_a3_height_scan() -> None:
    rng = Random(20261126)
    Z_symbol, W_symbol = sp.symbols("Z W")
    monomials = tuple(
        Z_symbol**i * W_symbol**j for j in range(2) for i in range(4)
    )
    for height in (10, 100, 1000):
        worst = (0, None)
        checked = 0
        while checked < 20:
            coefficients = [rng.randint(-height, height) for _ in monomials]
            if sp.gcd_list(coefficients) not in (1, -1):
                continue
            polynomial = sum(
                value * monomial
                for value, monomial in zip(coefficients, monomials)
            )
            family = orbit_family(polynomial, 2, 4, 3, 2)
            matrix, constant_row = integer_system(family, 0)
            data = quotient_data(matrix, constant_row)
            assert data is not None
            vector = hnf_certificate(
                matrix, constant_row, int(data["constant_index"])
            )
            expected = sp.zeros(matrix.rows, 1)
            expected[constant_row] = int(data["constant_index"])
            assert matrix * vector == expected
            norm = max(abs(int(value)) for value in vector)
            if norm > worst[0]:
                worst = (norm, polynomial)
            checked += 1
        print(
            f"A=3 random H={height} checked={checked}: "
            f"max-certified-linf={worst[0]} witness={worst[1]}"
        )


def run() -> None:
    scan(1, None)
    scan(2, 20)
    fibonacci_height_scan()
    random_height_scan()
    random_a3_height_scan()


if __name__ == "__main__":
    run()
