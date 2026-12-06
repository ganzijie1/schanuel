#!/usr/bin/env python3
"""Exact finite checks for the local mixed exp--log jet map.

This checks dimensions and rank only.  It does not check the arithmetic
lower bound or any asymptotic multi-centre interpolation theorem.
"""

from fractions import Fraction
from math import comb


def add(a, b, d):
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
            for i in range(d + 1)]


def mul(a, b, d):
    out = [Fraction(0) for _ in range(d + 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j <= d:
                out[i + j] += x * y
    return out


def power(a, n, d):
    out = [Fraction(1)] + [Fraction(0)] * d
    for _ in range(n):
        out = mul(out, a, d)
    return out


def log_one_plus(a, d):
    """log(1+a), where a[0]=0, modulo t^(d+1)."""
    out = [Fraction(0) for _ in range(d + 1)]
    p = [Fraction(1)] + [Fraction(0)] * d
    for k in range(1, d + 1):
        p = mul(p, a, d)
        sign = 1 if k % 2 else -1
        out = add(out, [sign * x / k for x in p], d)
    return out


def rank(matrix):
    a = [row[:] for row in matrix]
    r = 0
    for c in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        q = a[r][c]
        a[r] = [x / q for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                q = a[i][c]
                a[i] = [x - q * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def matrix_for(d, lam):
    # t = Y/y-1 and
    # X-X(a) = u + log(1 + lam*log(1+t)), lam=1/(1+a).
    t = [Fraction(0), Fraction(1)] + [Fraction(0)] * (d - 1)
    inner_log = log_one_plus(t, d)
    phi = log_one_plus([lam * x for x in inner_log], d)
    one_plus_t = [Fraction(1), Fraction(1)] + [Fraction(0)] * (d - 1)

    cols = [(h, alpha) for h in range(d + 1)
            for alpha in range(d + 1 - h)]
    rows = [(s, beta) for s in range(d + 1)
            for beta in range(d + 1 - s)]
    matrix = []
    for s, beta in rows:
        row = []
        for h, alpha in cols:
            if beta > alpha:
                row.append(Fraction(0))
                continue
            series = mul(power(one_plus_t, h, d),
                         power(phi, alpha - beta, d), d)
            row.append(Fraction(comb(alpha, beta)) * series[s])
        matrix.append(row)
    return rows, cols, matrix


def main():
    for lam in (Fraction(1), Fraction(1, 2), Fraction(1, 3)):
        for d in range(0, 9):
            rows, cols, matrix = matrix_for(d, lam)
            expected = comb(d + 2, 2)
            assert len(rows) == len(cols) == expected
            assert rank(matrix) == expected
        print(f"lambda={lam}: full rank through total jet order 8")
    print("PASS: local mixed jet dimensions and maps are exact.")


if __name__ == "__main__":
    main()
