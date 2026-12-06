#!/usr/bin/env python3
"""Exact audits for Note 1896's finite beta/Cauchy lift."""

from fractions import Fraction
from math import comb, factorial, lcm


def beta_moment(m, b, k, q):
    return Fraction(factorial(m+b+k) * factorial(q),
                    factorial(m+b+k+q+1))


def lcm_prefix(n):
    out = 1
    for j in range(1, n+1):
        out = lcm(out, j)
    return out


def det_fraction(matrix):
    a = [row[:] for row in matrix]
    out = Fraction(1)
    n = len(a)
    for col in range(n):
        pivot = next(i for i in range(col, n) if a[i][col])
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            out = -out
        value = a[col][col]
        out *= value
        for j in range(col, n):
            a[col][j] /= value
        for i in range(col+1, n):
            value = a[i][col]
            for j in range(col, n):
                a[i][j] -= value * a[col][j]
    return out


def vp_integer(x, p):
    out = 0
    while x and x % p == 0:
        x //= p
        out += 1
    return out


def vp_fraction(x, p):
    return vp_integer(x.numerator, p) - vp_integer(x.denominator, p)


def vandermonde(nodes):
    out = 1
    for i in range(len(nodes)):
        for j in range(i+1, len(nodes)):
            out *= nodes[j] - nodes[i]
    return out


def main():
    for m in range(8):
        for b in range(4):
            for k in range(6):
                for q in range(6):
                    h = beta_moment(m, b, k, q)
                    N = m+b+k+q+1
                    assert lcm_prefix(N) % h.denominator == 0

    for m in range(8):
        for b in range(3):
            for q in range(5):
                for a in range(6):
                    filtered = sum(((-1)**j * comb(a, j)
                                    * beta_moment(m, b, j, q)
                                    for j in range(a+1)), Fraction(0))
                    expected = Fraction(factorial(m+b) * factorial(q+a),
                                        factorial(m+b+q+a+1))
                    assert filtered == expected

    samples = [(0, 0, [0, 1, 3]), (2, 1, [1, 4, 6]),
               (1, 3, [0, 2, 5, 7])]
    for b, q, nodes in samples:
        n = len(nodes)
        matrix = [[Fraction(factorial(m+b) * factorial(q+a),
                            factorial(m+b+q+a+1))
                   for a in range(n)] for m in nodes]
        direct = det_fraction(matrix)
        closed = Fraction(((-1)**(n*(n-1)//2) * vandermonde(nodes)
                           * __import__('math').prod(factorial(m+b) for m in nodes)
                           * __import__('math').prod(factorial(q+a) for a in range(n))),
                          __import__('math').prod(factorial(m+b+q+n) for m in nodes))
        assert direct == closed
        for p in (2, 3, 5, 7):
            assert vp_integer(vandermonde(nodes), p) >= sum(
                vp_integer(factorial(j), p) for j in range(n))

    n, b, q, L = 4, 0, 0, 8
    nodes = [4, 5, 6, 7]
    D = L+b+n+q-1
    ell = lcm_prefix(D)
    matrix = [[Fraction(factorial(m+b) * factorial(q+a),
                        factorial(m+b+q+a+1))
               for a in range(n)] for m in nodes]
    assert D == 11
    assert vp_fraction(det_fraction(matrix) * ell**n, 2) == 0

    print("Note 1896 finite Cauchy-lift arithmetic ledgers: PASS")


if __name__ == "__main__":
    main()
