#!/usr/bin/env python3
"""Exact checks for the Gross--Richards reduction in Note 1956."""

from fractions import Fraction
from math import factorial


def rising(a, h):
    out = Fraction(1)
    for j in range(h):
        out *= a + j
    return out


def determinant(a):
    a = [[Fraction(v) for v in row] for row in a]
    out = Fraction(1)
    for j in range(len(a)):
        p = next(i for i in range(j, len(a)) if a[i][j])
        if p != j:
            a[j], a[p] = a[p], a[j]
            out = -out
        pivot = a[j][j]
        out *= pivot
        for k in range(j, len(a)):
            a[j][k] /= pivot
        for i in range(j + 1, len(a)):
            q = a[i][j]
            for k in range(j, len(a)):
                a[i][k] -= q * a[j][k]
    return out


def vandermonde(x):
    out = Fraction(1)
    for i in range(len(x)):
        for j in range(i + 1, len(x)):
            out *= x[j] - x[i]
    return out


def partitions(m, R, cap=None):
    if m == 0:
        yield ()
        return
    if cap is None:
        cap = R
    for x in range(cap, -1, -1):
        for tail in partitions(m - 1, R, x):
            yield (x,) + tail


def schur(lam, x):
    m = len(lam)
    numerator = determinant([[x[i] ** (lam[j] + m - 1 - j) for j in range(m)] for i in range(m)])
    return numerator / vandermonde(x)


def generalized_pochhammer(a, lam):
    out = Fraction(1)
    for i, row in enumerate(lam, start=1):
        for j in range(1, row + 1):
            out *= a + j - i
    return out


def w_epsilon(L, s, h, eps):
    M = L - 1
    return (
        rising(-2 * L, h) * rising(-M, h) * rising(1, h)
        / (rising(1 - 2 * L, h) * rising(-(L + s), h)
           * rising(-M + eps, h) * factorial(h))
    )


def rho(L, s, h):
    A = L + s + 1
    return Fraction(factorial(A - h - 1), factorial(A - 1)) * Fraction(2 * L, 2 * L - h)


def kernel(L, s, eps, t):
    return sum(w_epsilon(L, s, h, eps) * t**h for h in range(L))


def tau_partition(L, s, m, eps, x, y):
    R, B, C = L - m, 2 * L - m, L + s + 1 - m
    out = Fraction(0)
    for lam in partitions(m, R):
        q = (generalized_pochhammer(-B - 1, lam) * generalized_pochhammer(-R, lam)
             / (generalized_pochhammer(-B, lam) * generalized_pochhammer(-C, lam)
                * generalized_pochhammer(-R + eps, lam)))
        out += schur(lam, x) * schur(lam, y) * q
    return out


def tau_determinant(L, s, m, eps, x, y):
    matrix = [[kernel(L, s, eps, x[i] * y[j]) for j in range(m)] for i in range(m)]
    base = vandermonde(x) * vandermonde(y)
    for h in range(m):
        base *= w_epsilon(L, s, h, eps)
    return determinant(matrix) / base


def tau_confluent(L, s, m):
    weights = [Fraction((-1) ** h) * rho(L, s, h) for h in range(L)]
    moments = [sum(weights[h] * h**d for h in range(L)) for d in range(2 * m - 1)]
    numerator = determinant([[moments[i + j] for j in range(m)] for i in range(m)])
    denominator = Fraction(1)
    for j in range(m):
        denominator *= factorial(j) ** 2 * weights[j]
    return numerator / denominator


def tau_limit_partition(L, s, m):
    R, B, C = L - m, 2 * L - m, L + s + 1 - m
    out = Fraction(0)
    for lam in partitions(m, R):
        dim = Fraction(1)
        for i in range(m):
            for j in range(i + 1, m):
                dim *= Fraction(lam[i] - lam[j] + j - i, j - i)
        q = Fraction(generalized_pochhammer(-B - 1, lam),
                     generalized_pochhammer(-B, lam) * generalized_pochhammer(-C, lam))
        out += dim * dim * q
    return out


def main():
    for L, s, m, eps in [(5, 2, 2, Fraction(1, 3)), (6, 3, 3, Fraction(2, 5))]:
        x = [Fraction(i + 1) for i in range(m)]
        y = [Fraction(2 * i + 1) for i in range(m)]
        assert tau_partition(L, s, m, eps, x, y) == tau_determinant(L, s, m, eps, x, y)

    for L, s in [(5, 2), (6, 3), (118, 14)]:
        for h in range(L):
            limiting = rising(-2 * L, h) / (rising(1 - 2 * L, h) * rising(-(L + s), h))
            assert limiting == (-1) ** h * rho(L, s, h)

    for L, s, m in [(5, 2, 1), (5, 2, 3), (6, 3, 4)]:
        assert tau_confluent(L, s, m) == tau_limit_partition(L, s, m)

    L, s = 118, 14
    assert (L - 1) % 2 == 1
    assert rho(L, s, 0) == 1
    assert (-1) ** (L - 1) * rho(L, s, L - 1) < 0

    print("generic Gross--Richards determinant checks passed")
    print("hard-wall limit equals the truncated Euler Wronskian exactly")
    print("even-N scalar kernel has positive constant and negative leading coefficient")


if __name__ == "__main__":
    main()

