#!/usr/bin/env python3
"""Exact checks for Note 1573's reversible-window transport."""

from fractions import Fraction
from math import gcd


def egcd(a, b):
    if b == 0:
        return abs(a), 1 if a >= 0 else -1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def bezout(values):
    g, coeffs = 0, []
    for value in values:
        new_g, x, y = egcd(g, value)
        coeffs = [x * c for c in coeffs] + [y]
        g = new_g
    return g, coeffs


def matmul(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b)))
         for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def companion(coeff):
    s = len(coeff)
    c = [[Fraction(0) for _ in range(s)] for _ in range(s)]
    for i in range(s - 1):
        c[i][i + 1] = 1
    c[-1] = list(map(Fraction, coeff))
    return c


def companion_inverse(coeff):
    s, u = len(coeff), Fraction(coeff[0])
    inv = [[Fraction(0) for _ in range(s)] for _ in range(s)]
    inv[0][-1] = 1 / u
    for k in range(1, s):
        inv[0][k - 1] = -Fraction(coeff[k]) / u
        inv[k][k - 1] = 1
    return inv


def identity(n):
    return [[Fraction(i == j) for j in range(n)] for i in range(n)]


def row_times(row, matrix):
    return [sum(row[k] * matrix[k][j] for k in range(len(row)))
            for j in range(len(matrix[0]))]


def main():
    # Unit-ended, varying order-three recurrence.
    coeffs = [
        [1, 2, -1], [-1, 3, 2], [1, -2, 4],
        [-1, 1, -3], [1, 5, 1], [-1, -1, 2],
    ]
    seq = [6, 10, 14]
    for c in coeffs:
        seq.append(sum(c[k] * seq[-3 + k] for k in range(3)))

    g0, q0_int = bezout(seq[:3])
    q0 = list(map(Fraction, q0_int))
    assert sum(q0[k] * seq[k] for k in range(3)) == g0

    p = identity(3)
    for j, c in enumerate(coeffs, start=1):
        cj, inv = companion(c), companion_inverse(c)
        assert matmul(cj, inv) == identity(3)
        assert matmul(inv, cj) == identity(3)
        p = matmul(cj, p)

        # q_j = q_0 P_j^{-1}; accumulate inverse transitions on the right.
        pinv = identity(3)
        for old_c in coeffs[:j]:
            pinv = matmul(pinv, companion_inverse(old_c))
        qj = row_times(q0, pinv)
        window = list(map(Fraction, seq[j:j + 3]))
        assert sum(qj[k] * window[k] for k in range(3)) == g0
        assert gcd(gcd(abs(seq[j]), abs(seq[j + 1])), abs(seq[j + 2])) == g0

    print("PASS: companion inverses and exact Bezout transport")
    print("PASS: every sliding three-term ideal equals the anchor ideal")


if __name__ == "__main__":
    main()
