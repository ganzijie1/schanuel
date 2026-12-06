#!/usr/bin/env python3
"""Exact finite audits for Note 1868; (4.3) remains an all-D conjecture."""

from math import comb

import sympy as sp


def v2(q):
    q = sp.Rational(q)
    n, d = abs(int(q.p)), int(q.q)
    ans = 0
    while n and n % 2 == 0:
        n //= 2
        ans += 1
    while d % 2 == 0:
        d //= 2
        ans -= 1
    return ans


def derivative_data(N):
    a = [0] * N
    for n in range(N - 1):
        a[n + 1] = ((-1) ** n + 2 * sum(
            comb(n, k) * (-1) ** (n - k) * a[k]
            for k in range(n + 1)))
    b = [sum(comb(n, k) * a[k] * a[n - k]
             for k in range(n + 1)) for n in range(N)]
    return a, b


def blocks(D):
    a, b = derivative_data(3 * D)
    F = sp.Matrix(2 * D, D, lambda r, j:
                  comb(D + r, j) * a[D + r - j])
    G = sp.Matrix(2 * D, D, lambda r, j:
                  comb(D + r, j) * b[D + r - j])
    return a, F[:D, :], G[:D, :], F[D:, :], G[D:, :]


def main():
    for D in range(1, 7):
        a, A, B, C, E = blocks(D)
        assert all(x % 2 for x in a[1:])
        pascal = sp.Matrix(D, D, lambda r, j: comb(D + r, j))
        assert pascal.det() == 1
        assert int(A.det()) % 2 == 1

        M = A.row_join(B).col_join(C.row_join(E))

        # Direct audit of det K = 2^(-D) det M in the standard layer order.
        _, b = derivative_data(3 * D)
        K = sp.zeros(3 * D, 3 * D)
        for n in range(3 * D):
            for j in range(D):
                K[n, j] = int(n == j)
                if n >= j:
                    K[n, D + j] = comb(n, j) * a[n - j]
                    K[n, 2 * D + j] = sp.Rational(
                        comb(n, j) * b[n - j], 2)
        assert K.det() == sp.Rational(M.det(), 2 ** D)

        S = E - C * A.inv() * B
        assert sp.factor(M.det() - A.det() * S.det()) == 0
        assert [v2(S[:k, :k].det()) for k in range(1, D + 1)] == [
            k * D for k in range(1, D + 1)]
        assert v2(M.det()) == D * D

    print("PASS: Note 1868 exact reduction and finite Schur audits")


if __name__ == "__main__":
    main()
