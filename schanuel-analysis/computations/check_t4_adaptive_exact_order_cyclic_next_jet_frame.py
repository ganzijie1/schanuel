#!/usr/bin/env python3
"""Exact low-memory checks for the adaptive cyclic next-jet frame."""

from fractions import Fraction
from itertools import combinations
from math import factorial


def rank(rows):
    a = [[Fraction(x) for x in row] for row in rows]
    if not a:
        return 0
    m, n = len(a), len(a[0])
    pivot_row = 0
    for col in range(n):
        pivot = next((i for i in range(pivot_row, m) if a[i][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][col]
        a[pivot_row] = [x / scale for x in a[pivot_row]]
        for i in range(m):
            if i != pivot_row and a[i][col]:
                scale = a[i][col]
                a[i] = [x - scale * y for x, y in zip(a[i], a[pivot_row])]
        pivot_row += 1
        if pivot_row == m:
            break
    return pivot_row


def nullspace(rows, ncols):
    a = [[Fraction(x) for x in row] for row in rows]
    pivots = []
    cursor = 0
    for col in range(ncols):
        pivot = next((i for i in range(cursor, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[cursor], a[pivot] = a[pivot], a[cursor]
        scale = a[cursor][col]
        a[cursor] = [x / scale for x in a[cursor]]
        for i in range(len(a)):
            if i != cursor and a[i][col]:
                scale = a[i][col]
                a[i] = [x - scale * y for x, y in zip(a[i], a[cursor])]
        pivots.append(col)
        cursor += 1
    free = [j for j in range(ncols) if j not in pivots]
    basis = []
    for free_col in free:
        vector = [Fraction(0) for _ in range(ncols)]
        vector[free_col] = 1
        for i, pivot_col in enumerate(pivots):
            vector[pivot_col] = -a[i][free_col]
        basis.append(vector)
    return basis


def synthetic_cyclic_frame(max_r=6):
    for r in range(1, max_r + 1):
        nu = 5 * r + 3
        t_ad = nu - 2 * r + 1
        # Derivative-normalized jets of P: exact order nu, with arbitrary
        # nonzero tail above nu.
        p_jets = [0] * nu + [7] + [11 + k for k in range(4 * r + 4)]
        columns = list(range(2 * r))
        rows = list(range(t_ad, t_ad + 2 * r))
        matrix = [[p_jets[k + h] for h in columns] for k in rows]
        assert rank(matrix) == 2 * r

        next_rows = rows[:r]
        deep_columns = list(range(r))
        quotient_columns = list(range(r, 2 * r))
        deep_image = [[p_jets[k + h] for h in deep_columns] for k in next_rows]
        quotient_image = [
            [p_jets[k + h] for h in quotient_columns] for k in next_rows
        ]
        assert rank(deep_image) == 0
        assert rank(quotient_image) == r

        # Exact-order vectors have pairwise distinct leading positions, so
        # precisely the first r span the intersection with Lambda_(T+r).
        orders = [nu - h for h in columns]
        assert all(order >= t_ad + r for order in orders[:r])
        assert all(t_ad <= order < t_ad + r for order in orders[r:])


def origin_row(a_degree, b_degree, derivative):
    row = []
    for i in range(a_degree + 1):
        for j in range(b_degree + 1):
            if i > derivative:
                row.append(0)
                continue
            falling = 1
            for h in range(i):
                falling *= derivative - h
            row.append(falling * j ** (derivative - i))
    return row


def apply_d(vector, a_degree, b_degree):
    result = [Fraction(0) for _ in vector]
    for i in range(a_degree + 1):
        for j in range(b_degree + 1):
            value = vector[i * (b_degree + 1) + j]
            result[i * (b_degree + 1) + j] += j * value
            if i:
                result[(i - 1) * (b_degree + 1) + j] += i * value
    return result


def literal_coefficient_box_frame():
    a_degree, b_degree, nu, r = 3, 2, 7, 2
    ncols = (a_degree + 1) * (b_degree + 1)
    prefix = [origin_row(a_degree, b_degree, k) for k in range(nu)]
    kernel = nullspace(prefix, ncols)
    next_row = origin_row(a_degree, b_degree, nu)
    seed = next(
        vector
        for vector in kernel
        if sum(x * y for x, y in zip(next_row, vector)) != 0
    )

    orbit = [seed]
    for _ in range(1, 2 * r):
        previous = orbit[-1]
        current = apply_d(previous, a_degree, b_degree)
        assert sum(abs(x) for x in current) <= (a_degree + b_degree) * sum(
            abs(x) for x in previous
        )
        orbit.append(current)

    t_ad = nu - 2 * r + 1
    next_rows = [origin_row(a_degree, b_degree, k) for k in range(t_ad, t_ad + r)]
    images = [
        [sum(row[j] * vector[j] for j in range(ncols)) for vector in orbit]
        for row in next_rows
    ]
    assert rank([row[:r] for row in images]) == 0
    assert rank([row[r:] for row in images]) == r
    assert rank(orbit) == 2 * r


def sharp_schubert_window():
    n, codimension, target_r = 14, 7, 3
    dimension = n - codimension
    # In jet coordinates this subspace has pivots C,...,n-1 and attains
    # a_i=C+i-1 exactly.
    rows = []
    for pivot in range(codimension, n):
        row = [0] * n
        row[pivot] = 1
        rows.append(row)
    assert rank(rows) == dimension
    pivots = [next(i for i, value in enumerate(row) if value) for row in rows]
    assert pivots[:target_r] == list(range(codimension, codimension + target_r))


def determinant(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    value = Fraction(1)
    for col in range(len(a)):
        pivot = next(i for i in range(col, len(a)) if a[i][col])
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            value = -value
        diagonal = a[col][col]
        value *= diagonal
        for i in range(col + 1, len(a)):
            scale = a[i][col] / diagonal
            for j in range(col, len(a)):
                a[i][j] -= scale * a[col][j]
    return value


def vandermonde_local_units():
    nodes = [11, 13, 17, 19]
    ordinary = [[p**k for k in range(len(nodes))] for p in nodes]
    ordinary_det = int(determinant(ordinary))
    expected = 1
    for i, j in combinations(range(len(nodes)), 2):
        expected *= nodes[j] - nodes[i]
    assert ordinary_det == expected
    assert all(ordinary_det % p for p in nodes)

    # Nonconsecutive pivots with positive initial exponent have a labelled
    # prime factor even though the rational determinant is nonzero.
    generalized_nodes = [5, 7]
    exponents = [1, 2]
    generalized = [[p**e for e in exponents] for p in generalized_nodes]
    generalized_det = int(determinant(generalized))
    assert generalized_det != 0
    assert all(generalized_det % p == 0 for p in generalized_nodes)


def active_exponent_ledger():
    rho = Fraction(3, 5)
    u = Fraction(27, 20)
    halo = Fraction(32, 25)
    c_short = Fraction(17, 10)
    a_degree = Fraction(6, 5)
    gain = rho + u
    assert rho < 1
    assert halo < u
    assert 2 * rho < gain
    assert c_short > a_degree
    assert rho + c_short > gain
    assert rho + u == gain  # repeated clearing at T~U is only critical
    assert rho + c_short == Fraction(23, 10)
    assert gain == Fraction(39, 20)


def taylor_diagonal_content():
    nu, r = 13, 3
    t_ad = nu - 2 * r + 1
    b_nu = Fraction(2, 5)
    diagonal = [
        Fraction(factorial(nu), factorial(k)) * b_nu
        for k in range(t_ad, t_ad + r)
    ]
    assert all(value != 0 for value in diagonal)
    derivative_diagonal = [factorial(nu) * b_nu] * r
    assert all(value.denominator == 1 for value in derivative_diagonal)


def main():
    synthetic_cyclic_frame()
    literal_coefficient_box_frame()
    sharp_schubert_window()
    vandermonde_local_units()
    active_exponent_ledger()
    taylor_diagonal_content()
    print("adaptive 2r cyclic anti-triangular frame: PASS")
    print("literal bivariate coefficient-box orbit: PASS")
    print("sharp Schubert pivot window: PASS")
    print("ordinary/generalized Vandermonde local classification: PASS")
    print("active height and factorial exponent ledger: PASS")
    print("Taylor versus derivative-jet diagonal content: PASS")
    print("all exact low-memory checks: PASS")


if __name__ == "__main__":
    main()
