#!/usr/bin/env python3
"""Exact coefficient-level check of the six-state displacement factorization."""

import importlib.util
from pathlib import Path

from flint import fmpq, fmpq_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "note1925", HERE / "check-note1925-compressed-pairing-displacement.py"
)
NOTE1925 = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(NOTE1925)


def dot(left, right):
    return sum((left[index] * right[index] for index in range(len(left))), fmpq(0))


def polynomial_data(graph):
    n, defect = graph.nrows(), graph.ncols()
    ambient = n + defect
    kernels = []
    projections = []
    for column in range(defect):
        projection = [graph[row, column] for row in range(n)]
        vector = [-value for value in projection] + [fmpq(0)] * defect
        vector[n + column] = fmpq(1)
        projections.append(projection)
        kernels.append(vector)
    defects = []
    for column in range(defect - 1):
        vector = [fmpq(0)] * ambient
        for degree in range(n):
            vector[degree] += projections[column + 1][degree]
            vector[degree + 1] -= projections[column][degree]
        defects.append(vector)
    return kernels, defects


def column_matrix(columns):
    if not columns:
        return fmpq_mat(0, 0)
    return fmpq_mat([[columns[column][row] for column in range(len(columns))]
                     for row in range(len(columns[0]))])


def audit(parameters, expected):
    x_graph, y_graph, pairing = NOTE1925.build_packet(*parameters)
    u_kernels, u_defects = polynomial_data(x_graph)
    j_kernels, j_defects = polynomial_data(y_graph)
    assert column_matrix(u_defects).rank() <= 4
    assert column_matrix(j_defects).rank() <= 2

    defect = pairing.nrows()
    direct = NOTE1925.diagonal_displacement(pairing)
    factored = fmpq_mat(defect - 1, defect - 1)
    first = fmpq_mat(defect - 1, defect - 1)
    second = fmpq_mat(defect - 1, defect - 1)
    for i in range(defect - 1):
        for j in range(defect - 1):
            shifted_u = [fmpq(0)] + u_kernels[j][:-1]
            first[i, j] = -dot(j_kernels[i + 1], u_defects[j])
            second[i, j] = -dot(j_defects[i], shifted_u)
            factored[i, j] = first[i, j] + second[i, j]
    assert factored == direct
    assert first.rank() <= 4
    assert second.rank() <= 2
    assert direct.rank() == expected


if __name__ == "__main__":
    audit((24, 2, 1, 4, 2), 6)
    audit((36, 3, 2, 5, 3), 6)
    audit((48, 4, 2, 7, 4), 6)
    print("Note 1927 six-state displacement factorization: PASS")

