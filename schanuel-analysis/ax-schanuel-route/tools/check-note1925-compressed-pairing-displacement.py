#!/usr/bin/env python3
"""Exact displacement diagnostics for the compressed kernel pairing."""

from math import comb, factorial

from flint import fmpq, fmpq_mat


def derangements(limit):
    values = [1, 0] + [0] * (limit - 1)
    for n in range(2, limit + 1):
        values[n] = (n - 1) * (values[n - 1] + values[n - 2])
    return values


def submatrix(matrix, rows, columns):
    return fmpq_mat([
        [matrix[i, j] for j in columns] for i in rows
    ])


def identity(size):
    return fmpq_mat([
        [int(i == j) for j in range(size)] for i in range(size)
    ])


def diagonal_displacement(matrix):
    return fmpq_mat([
        [
            matrix[i + 1, j + 1] - matrix[i, j]
            for j in range(matrix.ncols() - 1)
        ]
        for i in range(matrix.nrows() - 1)
    ])


def build_packet(n, g, h, b, q):
    length = n + b + q
    c_parameter = length + g
    ambient = length + 1
    limit = c_parameter + length + h + 2
    facts = [factorial(i) for i in range(limit + 1)]
    ders = derangements(limit)

    def g_moment(v):
        return sum(comb(h, ell) * ders[v + ell]
                   for ell in range(h + 1))

    def f_moment(v):
        return sum(comb(h, ell) * facts[v + ell]
                   for ell in range(h + 1))

    endpoint_rows = []
    for exponent in range(n - g):
        endpoint_rows.append([
            (-1) ** (c_parameter - 1 - exponent + m)
            * g_moment(c_parameter - 1 - exponent + m)
            for m in range(ambient)
        ])
    for exponent in range(g):
        endpoint_rows.append([0] + [
            (-1) ** (c_parameter - 2 - exponent + m)
            * f_moment(c_parameter - 2 - exponent + m)
            for m in range(1, ambient)
        ])
    endpoint = fmpq_mat(endpoint_rows)

    jacobi_transpose = fmpq_mat([
        [
            fmpq(
                factorial(r + b + k) * factorial(q),
                factorial(r + b + k + q + 1),
            )
            for r in range(ambient)
        ]
        for k in range(n)
    ])

    endpoint_left = submatrix(endpoint, range(n), range(n))
    endpoint_tail = submatrix(endpoint, range(n), range(n, ambient))
    jacobi_left = submatrix(jacobi_transpose, range(n), range(n))
    jacobi_tail = submatrix(
        jacobi_transpose, range(n), range(n, ambient)
    )
    assert endpoint_left.det() != 0
    assert jacobi_left.det() != 0
    x_graph = endpoint_left.solve(endpoint_tail)
    y_graph = jacobi_left.solve(jacobi_tail)
    defect = ambient - n
    pairing = identity(defect) + y_graph.transpose() * x_graph
    return x_graph, y_graph, pairing


def pivot_data(matrix):
    previous = fmpq(1)
    output = []
    for size in range(1, matrix.nrows() + 1):
        determinant = submatrix(
            matrix, range(size), range(size)
        ).det()
        pivot = determinant / previous
        previous = determinant
        output.append((
            1 if pivot > 0 else -1,
            len(str(abs(int(pivot.p)))),
            len(str(int(pivot.q))),
        ))
    return output


def audit_case(parameters, expected):
    x_graph, y_graph, pairing = build_packet(*parameters)
    ranks = (
        diagonal_displacement(x_graph).rank(),
        diagonal_displacement(y_graph).rank(),
        diagonal_displacement(pairing).rank(),
    )
    assert ranks == expected
    pivots = pivot_data(pairing)
    assert all(sign != 0 for sign, _, _ in pivots)
    assert pairing.det() != 0
    return {
        "parameters": parameters,
        "compressed_size": pairing.nrows(),
        "displacement_ranks_X_Y_P": ranks,
        "pivot_signs": tuple(item[0] for item in pivots),
        "pivot_digit_pairs": tuple(item[1:] for item in pivots),
    }


def main():
    cases = [
        ((12, 1, 1, 2, 1), (3, 2, 3)),
        ((24, 2, 1, 4, 2), (4, 2, 6)),
        ((36, 3, 2, 5, 3), (4, 2, 6)),
        ((48, 4, 2, 7, 4), (4, 2, 6)),
    ]
    outputs = [
        audit_case(parameters, expected)
        for parameters, expected in cases
    ]
    actual = outputs[-1]
    assert actual["compressed_size"] == 12
    assert actual["pivot_digit_pairs"][0] == (1324, 1264)
    assert actual["pivot_digit_pairs"][-1] == (2237, 2173)
    for output in outputs:
        print(output)
    print("Note 1925 compressed-pairing displacement: PASS")


if __name__ == "__main__":
    main()
