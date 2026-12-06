#!/usr/bin/env python3
"""Exact/finite audit for Note 1830.

The column-HNF orientation is important.  If A=M^T and H=U*A, solve
    x * H_top = -e_0^T,
then h_0=x*U_top and the rows U_bottom are the saturated integer kernel.
"""

from __future__ import annotations

import itertools
import math
from fractions import Fraction
from math import comb

from flint import fmpz_mat


def submatrix(matrix: fmpz_mat, rows: range, columns: range) -> fmpz_mat:
    return fmpz_mat(
        len(rows), len(columns), [matrix[i, j] for i in rows for j in columns]
    )


def egf_convolution(a: list[int], b: list[int], nmax: int) -> list[int]:
    return [
        sum(comb(n, k) * a[k] * b[n - k] for k in range(n + 1))
        for n in range(nmax)
    ]


def egf_power(a: list[int], exponent: int, nmax: int) -> list[int]:
    result = [1] + [0] * (nmax - 1)
    for _ in range(exponent):
        result = egf_convolution(result, a, nmax)
    return result


def jet_matrix(side: int, truncation: int) -> fmpz_mat:
    """Jets of p U^i V^j, 0 <= i,j < side, in ordinary derivatives."""
    number_columns = side * side
    assert 1 <= truncation <= number_columns
    u = [0] + [2**n for n in range(1, truncation)]
    v = [0] + [math.factorial(n - 1) for n in range(1, truncation)]
    p = [1] + [-2**n for n in range(1, truncation)]
    upowers = [egf_power(u, i, truncation) for i in range(side)]
    vpowers = [egf_power(v, j, truncation) for j in range(side)]
    columns = [
        egf_convolution(
            p, egf_convolution(upowers[i], vpowers[j], truncation), truncation
        )
        for i in range(side)
        for j in range(side)
    ]
    return fmpz_mat(
        truncation,
        number_columns,
        [columns[column][row] for row in range(truncation) for column in range(number_columns)],
    )


def affine_lattice(side: int, truncation: int):
    """Return M, an integer particular lift, and a saturated kernel basis.

    Return None when B=1 is not in the projected integer image.
    """
    matrix = jet_matrix(side, truncation)
    number_columns = side * side
    # A has the Hermite columns as rows.  Flint returns H=U*A.
    hermite, transform = matrix.transpose().hnf(transform=True)
    top = submatrix(hermite, range(truncation), range(truncation))
    rhs = fmpz_mat(truncation, 1, [-1] + [0] * (truncation - 1))
    # x*top=rhs^T, hence top^T*x^T=rhs.
    x_column = top.transpose().solve(rhs)
    if any(value.q != 1 for value in x_column.entries()):
        return None
    x = [int(value) for value in x_column.entries()]
    particular = [
        sum(x[i] * int(transform[i, j]) for i in range(truncation))
        for j in range(number_columns)
    ]
    kernel = [
        [int(transform[i, j]) for j in range(number_columns)]
        for i in range(truncation, number_columns)
    ]
    rhs_check = fmpz_mat(truncation, 1, [-1] + [0] * (truncation - 1))
    assert matrix * fmpz_mat(number_columns, 1, particular) == rhs_check
    if kernel:
        kernel_matrix = fmpz_mat(len(kernel), number_columns, sum(kernel, []))
        assert (matrix * kernel_matrix.transpose()).is_zero()
    return matrix, particular, kernel


def nearest_integer(value: Fraction) -> int:
    floor = value.numerator // value.denominator
    remainder = value - floor
    return floor + (1 if remainder > Fraction(1, 2) else 0)


def babai_coefficients(basis: list[list[int]], target: list[int]) -> list[int]:
    """Exact-rational nearest-plane coefficients for a small LLL basis."""
    dimension = len(basis)
    ambient = len(target)
    orthogonal: list[list[Fraction]] = []
    for i in range(dimension):
        star = [Fraction(value) for value in basis[i]]
        for j in range(i):
            denominator = sum(value * value for value in orthogonal[j])
            numerator = sum(
                Fraction(basis[i][k]) * orthogonal[j][k] for k in range(ambient)
            )
            mu = numerator / denominator
            star = [star[k] - mu * orthogonal[j][k] for k in range(ambient)]
        orthogonal.append(star)
    residual = [Fraction(value) for value in target]
    coefficients = [0] * dimension
    for i in reversed(range(dimension)):
        denominator = sum(value * value for value in orthogonal[i])
        numerator = sum(residual[k] * orthogonal[i][k] for k in range(ambient))
        coefficient = nearest_integer(numerator / denominator)
        coefficients[i] = coefficient
        residual = [
            residual[k] - coefficient * basis[i][k] for k in range(ambient)
        ]
    return coefficients


def finite_upper_bound(side: int, truncation: int, radius: int = 1):
    """LLL + exact Babai + a finite coefficient box; this is only an upper bound."""
    data = affine_lattice(side, truncation)
    if data is None:
        return None
    matrix, particular, kernel = data
    if not kernel:
        return max(abs(value) for value in particular), particular
    number_columns = side * side
    reduced_matrix = fmpz_mat(len(kernel), number_columns, sum(kernel, [])).lll()
    reduced = [
        [int(reduced_matrix[i, j]) for j in range(number_columns)]
        for i in range(len(kernel))
    ]
    center = babai_coefficients(reduced, [-value for value in particular])
    best_norm = None
    best_vector = None
    for offset in itertools.product(range(-radius, radius + 1), repeat=len(kernel)):
        coefficients = [center[i] + offset[i] for i in range(len(kernel))]
        candidate = [
            particular[j]
            + sum(coefficients[i] * reduced[i][j] for i in range(len(kernel)))
            for j in range(number_columns)
        ]
        norm = max(abs(value) for value in candidate)
        if best_norm is None or norm < best_norm:
            best_norm, best_vector = norm, candidate
    rhs = fmpz_mat(truncation, 1, [-1] + [0] * (truncation - 1))
    assert matrix * fmpz_mat(number_columns, 1, best_vector) == rhs
    return best_norm, best_vector


def ceiling_division(a: int, b: int) -> int:
    return -((-a) // b)


def feasible_one_dimensional(
    particular: list[int], kernel: list[int], radius: int
) -> int | None:
    lower = None
    upper = None
    for a, b in zip(particular, kernel):
        if b == 0:
            if abs(a) > radius:
                return None
            continue
        if b > 0:
            lo = ceiling_division(-radius - a, b)
            hi = (radius - a) // b
        else:
            lo = ceiling_division(radius - a, b)
            hi = (-radius - a) // b
        lower = lo if lower is None else max(lower, lo)
        upper = hi if upper is None else min(upper, hi)
        if lower > upper:
            return None
    return 0 if lower is None else lower


def exact_one_dimensional_cvp(side: int, truncation: int):
    """Exact l-infinity CVP when the integer kernel has rank one."""
    data = affine_lattice(side, truncation)
    assert data is not None
    matrix, particular, kernel_basis = data
    assert len(kernel_basis) == 1
    kernel = kernel_basis[0]
    low = 0
    high = max(abs(value) for value in particular)
    while low < high:
        middle = (low + high) // 2
        if feasible_one_dimensional(particular, kernel, middle) is None:
            low = middle + 1
        else:
            high = middle
    coefficient = feasible_one_dimensional(particular, kernel, low)
    assert coefficient is not None
    vector = [a + coefficient * b for a, b in zip(particular, kernel)]
    assert max(abs(value) for value in vector) == low
    rhs = fmpz_mat(truncation, 1, [-1] + [0] * (truncation - 1))
    assert matrix * fmpz_mat(side * side, 1, vector) == rhs
    return low, vector


def run_audit() -> None:
    # Exact rank-one CVP certificates: here upper and lower bounds coincide.
    assert exact_one_dimensional_cvp(3, 8)[0] == 204_144
    assert exact_one_dimensional_cvp(4, 15)[0] == (
        2_442_648_909_387_584_244_128_507_325_600
    )

    # Reproducible finite upper bounds.  No optimality is claimed here.
    expected = {
        (4, 8): 48,
        (4, 9): 756,
        (4, 10): 14_791,
        (5, 17): 3_956_197_008,
        (5, 18): 63_026_576_354,
        (5, 19): 1_121_153_473_440,
    }
    for parameters, norm in expected.items():
        result = finite_upper_bound(*parameters)
        assert result is not None
        assert result[0] == norm, (parameters, result[0], norm)

    # Projection saturation ends before the square endpoint in this sample.
    assert affine_lattice(5, 20) is not None
    assert affine_lattice(5, 21) is None

    print("PASS: exact affine HNF, saturated kernel, finite CVP bounds")


if __name__ == "__main__":
    run_audit()
