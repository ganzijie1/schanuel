#!/usr/bin/env python3
"""Exact checks for Note 1814's non-Kronecker full-simplex determinant."""

from fractions import Fraction
from math import comb, factorial, log


def mul(a, b, degree):
    out = [Fraction(0) for _ in range(degree + 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j <= degree:
                out[i + j] += x * y
    return out


def power(a, n, degree):
    out = [Fraction(1)] + [Fraction(0)] * degree
    for _ in range(n):
        out = mul(out, a, degree)
    return out


def simplex(h):
    return [(r, a, total - r - a) for total in range(h + 1)
            for r in range(total + 1) for a in range(total - r + 1)]


def entry(row, col, h):
    r, p, q = row
    s, a, b = col
    if r < s or p > a or q > b:
        return Fraction(0)
    exp_residual = [Fraction(0), Fraction(0)] + [Fraction(1, factorial(n)) for n in range(2, h + 1)]
    log_residual = [Fraction(0), Fraction(0)] + [Fraction((-1) ** (n + 1), n) for n in range(2, h + 1)]
    series = mul(power(exp_residual, a - p, h), power(log_residual, b - q, h), h)
    return Fraction(comb(a, p) * comb(b, q)) * series[r - s]


def rank(matrix):
    a = [row[:] for row in matrix]
    r = 0
    for c in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        z = a[r][c]
        a[r] = [x / z for x in a[r]]
        for i in range(r + 1, len(a)):
            if a[i][c]:
                z = a[i][c]
                a[i] = [x - z * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def main():
    for h in range(0, 7):
        indices = simplex(h)
        expected = comb(h + 3, 3)
        assert len(indices) == expected
        matrix = [[entry(row, col, h) for col in indices] for row in indices]
        for i, row in enumerate(indices):
            assert matrix[i][i] == 1
            row_degree = sum(row)
            for j, col in enumerate(indices):
                if row_degree < sum(col):
                    assert matrix[i][j] == 0
                if row_degree == sum(col) and row != col:
                    assert matrix[i][j] == 0
        assert rank(matrix) == expected
        for row, values in zip(indices, matrix):
            scale = factorial(row[0])
            assert all((scale * x).denominator == 1 for x in values)
        print(f"H={h}: dimension={expected}, triangular determinant=1")

        # Every matched finite adapted shape is a principal submatrix of
        # the same triangular matrix and therefore also has determinant one.
        shapes = [indices[::2], indices[1::3],
                  [x for x in indices if x[1] == 0 or x[2] == 0]]
        position = {x: i for i, x in enumerate(indices)}
        for shape in shapes:
            submatrix = [[matrix[position[row]][position[col]]
                          for col in shape] for row in shape]
            assert rank(submatrix) == len(shape)

    for h in (8, 16, 32, 64, 128):
        collision = sum((r + 1) * (h - r + 1) ** 2 for r in range(h + 1))
        closed = (h + 1) * (h + 2) ** 2 * (h + 3) // 12
        assert collision == closed
        factorial_ledger = sum(comb(h - s + 2, 2) * log(factorial(s)) for s in range(2, h + 1))
        print(f"H={h}: collision/H^4={collision/h**4:.6f}, "
              f"factorial/(H^4 log H)={factorial_ledger/(h**4*log(h)):.6f}")
    print("PASS: full-simplex rank, unit determinant, integrality, and ledgers.")


if __name__ == "__main__":
    main()
