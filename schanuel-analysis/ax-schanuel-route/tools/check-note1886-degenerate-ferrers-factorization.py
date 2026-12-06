#!/usr/bin/env python3
"""Exact audits for Note 1886's all-order degenerate factorization."""

from itertools import combinations
from math import comb

import sympy as sp


def v2(q):
    q = sp.Rational(q)
    a, b, ans = abs(int(q.p)), int(q.q), 0
    if a == 0:
        return sp.oo
    while a % 2 == 0:
        a //= 2
        ans += 1
    while b % 2 == 0:
        b //= 2
        ans -= 1
    return ans


def degenerate_tail(D):
    """The g=1-exp(-V) Schur tail from its two jet layers."""
    N = 3 * D
    a = [0] + [(-1) ** (n - 1) for n in range(1, N)]
    b2 = [0] + [
        (-1) ** n * (2**n - 2) // 2 for n in range(1, N)
    ]
    F = sp.Matrix(
        2 * D, D, lambda r, j: comb(D + r, j) * a[D + r - j]
    )
    G = sp.Matrix(
        2 * D, D, lambda r, j: comb(D + r, j) * b2[D + r - j]
    )
    A, B, C, E = F[:D, :], G[:D, :], F[D:, :], G[D:, :]
    return E - C * A.inv() * B


def predicted_factors(D):
    z = sp.symbols("z")
    lseries = [
        sp.series(
            1 / ((1 + z) ** D * (1 + 2 * z) ** (j + 1)),
            z,
            0,
            D - j,
        )
        .removeO()
        .expand()
        for j in range(D)
    ]
    upoly = sp.expand(((1 - z) * (1 - z / 2)) ** D)
    L = sp.Matrix(
        D,
        D,
        lambda i, j: 0 if i < j else lseries[j].coeff(z, i - j),
    )
    U = sp.Matrix(
        D,
        D,
        lambda i, j: 0 if i > j else upoly.coeff(z, j - i),
    )
    return L, U


def main():
    for D in range(1, 13):
        T = degenerate_tail(D)
        L, U = predicted_factors(D)
        assert T == 2 ** (D - 1) * L * U
        assert L.det() == U.det() == 1
        assert all(x.q == 1 for x in map(sp.Rational, L))
        for i in range(D):
            for j in range(i, D):
                assert v2(U[i, j]) >= i - j

    # Includes non-leading, one-sided, and doubly excited packets.
    for D in range(1, 8):
        T = degenerate_tail(D)
        for r in range(1, D + 1):
            target_shift = r * (D - 1) + r * (r - 1) // 2
            for I in combinations(range(D), r):
                for J in combinations(range(D), r):
                    minor = T.extract(I, J).det()
                    assert v2(minor) >= target_shift - sum(J)

    print("PASS: Note 1886 degenerate factorization and all-minor bounds")


if __name__ == "__main__":
    main()
