#!/usr/bin/env python3
"""Audit the canonical square minor controlling the terminal window.

The old terminal sources use j=1,...,s-2 and the current packet uses j=0.
All rows have 0 <= t <= r <= 2s-4.  Removing only the even-t rows on the
last layer makes the old-source matrix square.
"""

from __future__ import annotations

import argparse
from math import comb, factorial, gcd, lcm, prod

from flint import fmpq, fmpq_mat, nmod_mat


def parameters(s):
    width = 2 * s - 2
    last = 2 * s - 4
    all_rows = [(r, t) for r in range(last + 1) for t in range(r + 1)]
    square_rows = ([(r, t) for r in range(last) for t in range(r + 1)]
                   + [(last, t) for t in range(1, last + 1, 2)])
    old_columns = [(j, a) for j in range(1, s - 1)
                   for a in range(width)]
    current_columns = [(0, a) for a in range(width)]
    return width, last, all_rows, square_rows, old_columns, current_columns


def entry_data(s, row, column):
    r, t = row
    j, a = column
    D = 2 * s + 1
    # alpha0 + K = 2s+2 and u=K-j.
    level = 2 * s + 2 + r - j - a
    lower = a + 2 * j - 2 * r + t - 2
    if level < 1 or lower < 0 or lower > D - a:
        return 0, 1
    return comb(D - a, lower), factorial(level)


def rational_matrix(s, rows, columns):
    matrix = fmpq_mat(len(rows), len(columns))
    for i, row in enumerate(rows):
        for h, column in enumerate(columns):
            numerator, denominator = entry_data(s, row, column)
            if numerator:
                matrix[i, h] = fmpq(numerator, denominator)
    return matrix


def modular_matrix(s, rows, columns, prime):
    matrix = nmod_mat(len(rows), len(columns), prime)
    for i, row in enumerate(rows):
        for h, column in enumerate(columns):
            numerator, denominator = entry_data(s, row, column)
            if numerator:
                matrix[i, h] = (numerator
                                * pow(denominator % prime, -1, prime))
    return matrix


def vstack_columns(left, right, prime):
    assert left.nrows() == right.nrows()
    out = nmod_mat(left.nrows(), left.ncols() + right.ncols(), prime)
    for i in range(out.nrows()):
        for j in range(left.ncols()):
            out[i, j] = left[i, j]
        for j in range(right.ncols()):
            out[i, left.ncols() + j] = right[i, j]
    return out


def audit(s, prime):
    if s < 3:
        return {"s": s, "vacuous": True}
    (width, last, all_rows, square_rows,
     old_columns, current_columns) = parameters(s)
    assert len(square_rows) == len(old_columns)
    omitted = [row for row in all_rows if row not in square_rows]
    assert omitted == [(last, t) for t in range(0, last + 1, 2)]

    triangle = [(p, x) for p in range(s - 2)
                for x in range(s - 2 - p)]
    row_ferrers = []
    for r, t in square_rows:
        epsilon = t % 2
        p = t // 2
        eta = (r - t) % 2
        x = (r - t) // 2
        row_ferrers.append((epsilon, eta, p, x))
    expected_ferrers = [(epsilon, eta, p, x)
                        for epsilon in range(2) for eta in range(2)
                        for p, x in triangle]
    assert sorted(row_ferrers) == sorted(expected_ferrers)

    column_ferrers = []
    for j, a in old_columns:
        delta = a % 2
        q = a // 2
        c = s - j - 2
        if q <= c:
            beta, p, x = 0, q, c - q
        else:
            beta, p, x = 1, c, q - c - 1
        column_ferrers.append((delta, beta, p, x))
    assert sorted(column_ferrers) == sorted(expected_ferrers)

    exact_old = rational_matrix(s, square_rows, old_columns)
    determinant = exact_old.det()
    expected_sign = (-1) ** ((s - 1) // 2)
    assert int(determinant.p) == expected_sign

    # Closed primitive integral normalization.  The row scale is the exact
    # lcm of its reduced denominators; after applying it, the column scale is
    # the exact gcd of the resulting integer column.
    row_scales = []
    for i, (r, t) in enumerate(square_rows):
        L = min(3 * s - 2 - r + t, 2 * s + 1 + t // 2)
        predicted = factorial(L)
        actual = 1
        for h in range(exact_old.ncols()):
            actual = lcm(actual, int(exact_old[i, h].q))
        assert actual == predicted
        row_scales.append(predicted)

    column_scales = []
    for h, (j, a) in enumerate(old_columns):
        height = min(a // 2, s - j - 2)
        predicted = factorial(height)
        actual = 0
        for i in range(exact_old.nrows()):
            scaled = exact_old[i, h] * row_scales[i]
            assert scaled.q == 1
            actual = gcd(actual, abs(int(scaled.p)))
        assert actual == predicted
        column_scales.append(predicted)

    normalized = fmpq_mat(exact_old.nrows(), exact_old.ncols())
    for i in range(exact_old.nrows()):
        for h in range(exact_old.ncols()):
            value = exact_old[i, h] * row_scales[i] / column_scales[h]
            assert value.q == 1
            normalized[i, h] = value
    assert normalized.det() == expected_sign

    square_old = modular_matrix(s, square_rows, old_columns, prime)
    square_current = modular_matrix(s, square_rows, current_columns, prime)
    assert square_old.rank() == square_old.ncols()
    coordinates = square_old.inv() * square_current

    # The square subsystem already implies every omitted wedge row.
    all_old = modular_matrix(s, all_rows, old_columns, prime)
    all_current = modular_matrix(s, all_rows, current_columns, prime)
    assert all_old * coordinates == all_current

    D = 2 * s + 1
    diagonal_blocks = []
    for j in range(1, s - 1):
        start = (j - 1) * width
        pairs = s - 1 - j
        values = []
        for p in range(pairs):
            rising = prod(D + h for h in range(j))
            expected = ((-1) ** (j - 1) * comb(p + j, j) * rising)
            row = start + 2 * p
            column = 2 * (p + j)
            assert int(coordinates[row, column]) == expected % prime
            assert int(coordinates[row + 1, column + 1]) == expected % prime
            values.append(expected)

        # The source-j block has exactly the predicted row support and rank.
        block = nmod_mat(width, width, prime)
        for i in range(width):
            for h in range(width):
                block[i, h] = coordinates[start + i, h]
        support = [i for i in range(width)
                   if any(block[i, h] for h in range(width))]
        assert support == list(range(2 * pairs))
        assert block.rank() == 2 * pairs
        diagonal_blocks.append((j, values))

    return {
        "s": s,
        "minor_size": len(square_rows),
        "omitted_top_even_rows": len(omitted),
        "determinant_numerator": int(determinant.p),
        "determinant_denominator_digits": len(str(determinant.q)),
        "primitive_integer_determinant": expected_sign,
        "four_ferrers_blocks_of_size": len(triangle),
        "wedge_closure_verified": True,
        "signed_pair_diagonals": diagonal_blocks,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[3, 4, 5, 6])
    parser.add_argument("--prime", type=int, default=1000003)
    args = parser.parse_args()
    for value in args.s:
        print(audit(value, args.prime), flush=True)
