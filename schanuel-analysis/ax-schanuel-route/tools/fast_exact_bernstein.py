"""FLINT-backed exact tensor Bernstein transforms.

This module is algebraically identical to the rational Python loops in
``check_reciprocal_ferrers_lambda3.py``.  It moves the separable affine
composition and basis changes into exact FLINT polynomial/matrix arithmetic.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import comb
import time

from flint import fmpq, fmpq_mat, fmpq_poly
import sympy as sp


@dataclass(frozen=True)
class FastBernsteinCertificate:
    rows: int
    columns: int
    boxes: int
    maximum_depth: int
    minimum_signed_coefficient: str
    affine_seconds: float
    forward_seconds: float
    inverse_seconds: float


def as_fmpq(value: sp.Expr) -> fmpq:
    numerator, denominator = sp.fraction(value)
    return fmpq(int(numerator), int(denominator))


def affine_power_matrix(
    polynomial: sp.Poly,
    x_interval: tuple[sp.Rational, sp.Rational],
    y_interval: tuple[sp.Rational, sp.Rational],
) -> fmpq_mat:
    """Return coefficients after the two rational affine substitutions."""
    degree_x = polynomial.degree(0)
    degree_y = polynomial.degree(1)
    coefficients = polynomial.as_dict()
    x0, x1 = map(as_fmpq, x_interval)
    y0, y1 = map(as_fmpq, y_interval)
    x_map = fmpq_poly([x0, x1 - x0])
    y_map = fmpq_poly([y0, y1 - y0])

    after_x = fmpq_mat(degree_x + 1, degree_y + 1)
    for j in range(degree_y + 1):
        row = fmpq_poly(
            [as_fmpq(coefficients.get((i, j), 0)) for i in range(degree_x + 1)]
        )(x_map)
        for i in range(len(row)):
            after_x[i, j] = row[i]

    result = fmpq_mat(degree_x + 1, degree_y + 1)
    for i in range(degree_x + 1):
        column = fmpq_poly([after_x[i, j] for j in range(degree_y + 1)])(
            y_map
        )
        for j in range(len(column)):
            result[i, j] = column[j]
    return result


def power_to_bernstein_matrix(degree: int) -> fmpq_mat:
    matrix = fmpq_mat(degree + 1, degree + 1)
    for k in range(degree + 1):
        for i in range(k + 1):
            matrix[k, i] = fmpq(comb(k, i), comb(degree, i))
    return matrix


def bernstein_to_power_matrix(degree: int) -> fmpq_mat:
    matrix = fmpq_mat(degree + 1, degree + 1)
    for i in range(degree + 1):
        for k in range(i + 1):
            matrix[i, k] = (
                (-1) ** (i - k)
                * comb(degree, k)
                * comb(degree - k, i - k)
            )
    return matrix


def midpoint_split_matrices(degree: int) -> tuple[fmpq_mat, fmpq_mat]:
    """Exact de Casteljau restriction matrices for [0,1/2] and [1/2,1]."""
    left = fmpq_mat(degree + 1, degree + 1)
    right = fmpq_mat(degree + 1, degree + 1)
    for k in range(degree + 1):
        for i in range(k + 1):
            left[k, i] = fmpq(comb(k, i), 2**k)
        for j in range(k, degree + 1):
            right[k, j] = fmpq(comb(degree - k, j - k), 2 ** (degree - k))
    return left, right


def signed_minimum(matrix: fmpq_mat, target_sign: int) -> fmpq:
    result = target_sign * matrix[0, 0]
    for i in range(matrix.nrows()):
        for j in range(matrix.ncols()):
            value = target_sign * matrix[i, j]
            if value < result:
                result = value
    return result


def certify_tensor_bernstein_sign(
    polynomial: sp.Poly,
    x_interval: tuple[sp.Rational, sp.Rational],
    y_interval: tuple[sp.Rational, sp.Rational],
    target_sign: int,
    depth_limit: int = 24,
) -> FastBernsteinCertificate:
    """Prove every tensor Bernstein coefficient has ``target_sign``.

    The inverse matrix identity is checked exactly over Q.  This version is a
    one-box checker; subdivision remains available in the reference checker.
    """
    assert target_sign in (-1, 1)
    degree_x = polynomial.degree(0)
    degree_y = polynomial.degree(1)

    started = time.perf_counter()
    power = affine_power_matrix(polynomial, x_interval, y_interval)
    affine_seconds = time.perf_counter() - started

    started = time.perf_counter()
    tx = power_to_bernstein_matrix(degree_x)
    ty = power_to_bernstein_matrix(degree_y)
    bernstein = tx * power * ty.transpose()
    forward_seconds = time.perf_counter() - started

    started = time.perf_counter()
    sx = bernstein_to_power_matrix(degree_x)
    sy = bernstein_to_power_matrix(degree_y)
    recovered = sx * bernstein * sy.transpose()
    assert recovered == power
    inverse_seconds = time.perf_counter() - started

    left_x, right_x = midpoint_split_matrices(degree_x)
    left_y, right_y = midpoint_split_matrices(degree_y)
    stack = [(bernstein, 0)]
    boxes = 0
    maximum_depth = 0
    certificate_minimum: fmpq | None = None
    while stack:
        current, depth = stack.pop()
        lower_bound = signed_minimum(current, target_sign)
        if lower_bound > 0:
            boxes += 1
            maximum_depth = max(maximum_depth, depth)
            if certificate_minimum is None or lower_bound < certificate_minimum:
                certificate_minimum = lower_bound
            continue
        if depth >= depth_limit:
            raise AssertionError(
                f"Bernstein sign not certified by depth {depth_limit}; "
                f"lower coefficient is {lower_bound}"
            )
        if depth % 2 == 0:
            stack.append((left_x * current, depth + 1))
            stack.append((right_x * current, depth + 1))
        else:
            stack.append((current * left_y.transpose(), depth + 1))
            stack.append((current * right_y.transpose(), depth + 1))
    assert certificate_minimum is not None

    return FastBernsteinCertificate(
        rows=degree_x + 1,
        columns=degree_y + 1,
        boxes=boxes,
        maximum_depth=maximum_depth,
        minimum_signed_coefficient=str(certificate_minimum),
        affine_seconds=affine_seconds,
        forward_seconds=forward_seconds,
        inverse_seconds=inverse_seconds,
    )
