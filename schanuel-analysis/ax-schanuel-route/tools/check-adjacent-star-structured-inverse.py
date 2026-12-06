"""Exact finite structure audit for Note 1729's adjacent-star minors."""

from __future__ import annotations

import importlib.util
import math
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def load_star_module():
    path = Path(__file__).with_name("check-adjacent-star-constant-span.py")
    spec = importlib.util.spec_from_file_location("adjacent_star", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def integer_bits(value):
    return abs(int(value)).bit_length()


def rational_bits(value):
    value = sp.Rational(value)
    return max(integer_bits(value.p), integer_bits(value.q))


def common_denominator_bits(vector):
    denominator = sp.Integer(1)
    for entry in vector:
        denominator = sp.ilcm(denominator, sp.Rational(entry).q)
    return integer_bits(denominator)


def primitive_columns(matrix):
    columns = []
    scales = []
    for col in range(matrix.cols):
        entries = [sp.Rational(matrix[row, col]) for row in range(matrix.rows)]
        denominator = sp.ilcm(*[entry.q for entry in entries])
        integers = [int(entry * denominator) for entry in entries]
        content = 0
        for entry in integers:
            content = math.gcd(content, abs(entry))
        integers = [entry // content for entry in integers]
        if next(entry for entry in integers if entry) < 0:
            integers = [-entry for entry in integers]
            content = -content
        columns.append(sp.Matrix(integers))
        scales.append(sp.Rational(content, denominator))
    return sp.Matrix.hstack(*columns), tuple(scales)


def bareiss_pivot_bits(matrix):
    A = [[int(matrix[i, j]) for j in range(matrix.cols)]
         for i in range(matrix.rows)]
    n = len(A)
    previous = 1
    pivots = []
    for k in range(n - 1):
        choices = [(abs(A[i][j]), i, j)
                   for i in range(k, n) for j in range(k, n) if A[i][j]]
        _, row, col = min(choices)
        A[k], A[row] = A[row], A[k]
        for current in A:
            current[k], current[col] = current[col], current[k]
        pivot = A[k][k]
        pivots.append(integer_bits(pivot))
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = A[i][j] * pivot - A[i][k] * A[k][j]
                assert numerator % previous == 0
                A[i][j] = numerator // previous
        for i in range(k + 1, n):
            A[i][k] = 0
        previous = pivot
    pivots.append(integer_bits(A[-1][-1]))
    return tuple(pivots)


def shift_displacement_rank(matrix):
    size = matrix.rows
    shift = sp.zeros(size)
    for index in range(1, size):
        shift[index, index - 1] = 1
    return (shift * matrix - matrix * shift).rank()


def audit_packet(r, T):
    star = load_star_module()
    packet = star.star_packet(r, T, details=True)
    M = packet.pop('_matrix')
    packet.pop('_polys')
    pivot_indices = packet.pop('_pivot_indices')
    P = M[:, pivot_indices]
    assert P.rows == P.cols and P.det() != 0
    target = sp.zeros(P.rows, 1)
    target[0] = 1
    solution = P.inv() * target
    assert P * solution == target

    primitive, scales = primitive_columns(P)
    assert P == primitive * sp.diag(*scales)
    determinant = sp.factor(primitive.det())
    smith = smith_normal_form(primitive, domain=ZZ)
    smith_diagonal = [abs(int(smith[i, i])) for i in range(smith.rows)]
    nonunit_smith = [entry for entry in smith_diagonal if entry != 1]
    primitive_target_solution = primitive.inv() * target

    record = {
        'packet': (r, T),
        'size': P.rows,
        'input_bits': packet['input_bits'],
        'certificate_bits': max(rational_bits(entry) for entry in solution),
        'primitive_det_bits': integer_bits(determinant),
        'smith_nonunits': len(nonunit_smith),
        'largest_smith_bits': max(integer_bits(entry) for entry in smith_diagonal),
        'primitive_target_denominator_bits': common_denominator_bits(
            primitive_target_solution),
        'original_target_denominator_bits': common_denominator_bits(solution),
        'bareiss_pivot_bits': bareiss_pivot_bits(primitive),
        'shift_displacement_rank': shift_displacement_rank(P),
        'all_leading_minors_nonzero': all(P[:k, :k].det() != 0
                                          for k in range(1, P.rows + 1)),
    }
    # A totally unimodular integer matrix has determinant 0 or +/-1.
    record['selected_minor_unimodular'] = abs(int(determinant)) == 1
    return record


def check_interpolation_determinant():
    # Evaluation at 0,...,D is not a free change of coefficient basis: its
    # determinant is the product of the factorials.
    for degree in range(1, 9):
        vandermonde = sp.Matrix([
            [node**power for power in range(degree + 1)]
            for node in range(degree + 1)
        ])
        expected = sp.prod(sp.factorial(k) for k in range(1, degree + 1))
        assert vandermonde.det() == expected


if __name__ == '__main__':
    packets = [(3, 1), (3, 2), (3, 3), (4, 3), (4, 4), (4, 5)]
    records = [audit_packet(*packet) for packet in packets]
    for record in records:
        print(record)
    expected = [
        # det bits, nonunit Smith count, largest Smith bits,
        # primitive target denominator bits, displacement rank
        (10, 2, 7, 7, 3),
        (43, 3, 25, 23, 5),
        (94, 5, 46, 40, 7),
        (171, 9, 46, 44, 10),
        (391, 11, 104, 103, 12),
        (552, 12, 264, 256, 14),
    ]
    for record, values in zip(records, expected):
        assert (record['primitive_det_bits'], record['smith_nonunits'],
                record['largest_smith_bits'],
                record['primitive_target_denominator_bits'],
                record['shift_displacement_rank']) == values
        assert not record['selected_minor_unimodular']
    check_interpolation_determinant()
    print('PASS: adjacent-star structured inverse audit completed')
