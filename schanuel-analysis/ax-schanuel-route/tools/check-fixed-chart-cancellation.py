#!/usr/bin/env python3
"""Exact finite audits for Note 1703's fixed-chart cancellation problem."""

from functools import reduce

import sympy as sp


X = sp.symbols("X")


def det_mod(matrix, prime):
    matrix = [[entry % prime for entry in row] for row in matrix]
    n = len(matrix)
    answer = 1
    for k in range(n):
        pivot = next((i for i in range(k, n) if matrix[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            matrix[k], matrix[pivot] = matrix[pivot], matrix[k]
            answer = -answer
        value = matrix[k][k]
        answer = answer * value % prime
        inverse = pow(value, -1, prime)
        for i in range(k + 1, n):
            multiplier = matrix[i][k] * inverse % prime
            for j in range(k + 1, n):
                matrix[i][j] = (
                    matrix[i][j] - multiplier * matrix[k][j]
                ) % prime
    return answer % prime


def interpolate_consecutive(values, prime):
    """Newton interpolation at 0,1,... over F_prime."""
    differences = [value % prime for value in values]
    coefficients = []
    while differences:
        coefficients.append(differences[0])
        differences = [
            (differences[i + 1] - differences[i]) % prime
            for i in range(len(differences) - 1)
        ]

    answer = [0]
    basis = [1]
    for k, coefficient in enumerate(coefficients):
        if k:
            inverse = pow(k, -1, prime)
            constant = -(k - 1) % prime
            next_basis = [0] * (len(basis) + 1)
            for i, value in enumerate(basis):
                next_basis[i] = (
                    next_basis[i] + value * constant * inverse
                ) % prime
                next_basis[i + 1] = (
                    next_basis[i + 1] + value * inverse
                ) % prime
            basis = next_basis
        if len(answer) < len(basis):
            answer.extend([0] * (len(basis) - len(answer)))
        for i, value in enumerate(basis):
            answer[i] = (answer[i] + coefficient * value) % prime

    while len(answer) > 1 and answer[-1] == 0:
        answer.pop()
    return sp.Poly(
        sum(value * X**i for i, value in enumerate(answer)),
        X,
        modulus=prime,
    )


def check_adjugate_positive_choice_and_dj():
    # Generic exact matrices verify both the u=1 adjugate vector and the
    # double-border Desnanot--Jacobi identity without numerical assumptions.
    A = sp.Matrix([[2, 1, 3, 4], [1, 3, 2, 5]])
    base = [0, 1]
    extras = [2, 3]
    AB = A[:, base]
    AE = A[:, extras]
    determinant = AB.det()
    outside = sp.ones(len(extras), 1)
    base_coordinates = -AB.adjugate() * AE * outside
    full = sp.Matrix.vstack(base_coordinates, determinant * outside)
    ordered_matrix = A[:, base + extras]
    assert ordered_matrix * full == sp.zeros(A.rows, 1)

    v = sp.Matrix([[3, 2, 7, 11]])
    w = sp.Matrix([[5, 1, 13, 17]])

    def border(row, extra):
        indices = base + [extra]
        return A[:, indices].col_join(row[:, indices]).det()

    ge_v, gf_v = (border(v, extra) for extra in extras)
    ge_w, gf_w = (border(w, extra) for extra in extras)
    indices = base + extras
    double = A[:, indices].col_join(v[:, indices]).col_join(
        w[:, indices]
    ).det()
    assert ge_v * gf_w - gf_v * ge_w == determinant * double
    assert (v[:, base + extras] * full)[0] == ge_v + gf_v


def modular_packet(S, T, r, prime=1009, base_value=2):
    alpha = next(value for value in range(prime)
                 if value * value % prime == 2)
    assert alpha == 439
    columns = sorted(
        ((i, j) for i in range(r) for j in range(r)),
        key=lambda column: float(column[0] + column[1] * 2**0.5),
    )
    N = S * T
    base = list(range(N))
    extras = list(range(N, r * r))
    rows = [(n, t) for n in range(S) for t in range(T)]
    edge = (0, T)

    # Only rows with n>0 carry Theta. This is a valid interpolation bound.
    degree_bound = T * S * (S - 1) // 2 * (r - 1)

    def entry(row, column, theta):
        n, t = row
        i, j = column
        beta = (i + j * alpha) % prime
        return (
            pow(beta, t, prime)
            * pow(base_value, i * n, prime)
            * pow(theta, j * n, prime)
        ) % prime

    def minor(indices, append_edge, theta):
        active_rows = rows + ([edge] if append_edge else [])
        matrix = [
            [entry(row, columns[column], theta) for column in indices]
            for row in active_rows
        ]
        return det_mod(matrix, prime)

    determinant = interpolate_consecutive(
        [minor(base, False, theta)
         for theta in range(degree_bound + 1)],
        prime,
    )
    residuals = [
        interpolate_consecutive(
            [minor(base + [extra], True, theta)
             for theta in range(degree_bound + 1)],
            prime,
        )
        for extra in extras
    ]
    common = reduce(sp.gcd, residuals).monic()
    legal = sp.gcd(common, determinant).monic()
    normalized = [sp.exquo(poly, legal) for poly in residuals]
    normalized_gcd = reduce(sp.gcd, normalized).monic()
    pair = next(
        (i, j)
        for i in range(len(normalized))
        for j in range(i + 1, len(normalized))
        if sp.gcd(normalized[i], normalized[j]).degree() == 0
    )
    return (
        determinant.degree(),
        [poly.degree() for poly in residuals],
        common.degree(),
        normalized_gcd.degree(),
        pair,
    )


def check_larger_packets():
    expected = {
        (2, 3, 4): (
            4, [4, 4, 5, 6, 4, 5, 6, 5, 6, 6], 0, 0, (0, 1)
        ),
        (3, 2, 4): (
            7, [7, 8, 10, 12, 8, 10, 12, 10, 12, 12], 0, 0, (0, 1)
        ),
        (2, 4, 4): (
            5, [6, 7, 5, 6, 7, 6, 7, 7], 0, 0, (0, 1)
        ),
    }
    for parameters, record in expected.items():
        assert modular_packet(*parameters) == record


def main():
    check_adjugate_positive_choice_and_dj()
    check_larger_packets()
    print("fixed lowest-chart cancellation audit: PASS")


if __name__ == "__main__":
    main()
