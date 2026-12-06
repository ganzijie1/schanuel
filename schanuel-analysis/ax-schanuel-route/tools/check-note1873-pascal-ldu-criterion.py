#!/usr/bin/env python3
"""Finite exact audits for Note 1873; PL1--PL3 remain all-D targets."""

from math import comb, factorial
import sympy as sp


def v2(q):
    q = sp.Rational(q)
    a, b, ans = abs(int(q.p)), int(q.q), 0
    while a and a % 2 == 0:
        a //= 2
        ans += 1
    while b % 2 == 0:
        b //= 2
        ans -= 1
    return ans


def actual_tail(D):
    N = 3 * D
    a = [0] * N
    for n in range(N - 1):
        a[n + 1] = (-1) ** n + 2 * sum(
            comb(n, k) * (-1) ** (n - k) * a[k]
            for k in range(n + 1))
    b = [sum(comb(n, k) * a[k] * a[n - k]
             for k in range(n + 1)) for n in range(N)]
    F = sp.Matrix(2 * D, D, lambda r, j:
                  comb(D + r, j) * a[D + r - j])
    G = sp.Matrix(2 * D, D, lambda r, j:
                  sp.Rational(comb(D + r, j) * b[D + r - j], 2))
    A, B = F[:D, :], G[:D, :]
    C, E = F[D:, :], G[D:, :]
    return E - C * A.inv() * B


def min_v(M):
    vals = [v2(x) for x in M if x]
    return min(vals) if vals else 10 ** 9


def main():
    for D in range(1, 13):
        T = actual_tail(D)
        L, U, perm = T.LUdecomposition()
        assert not perm
        P = sp.diag(*[U[i, i] for i in range(D)])
        Q = P.inv() * U
        assert T == L * P * Q

        assert all(v2(P[i, i]) == D - 1 for i in range(D))
        assert [v2(T[:k, :k].det()) for k in range(1, D + 1)] == [
            k * (D - 1) for k in range(1, D + 1)]
        assert min_v(L) >= 0 and min_v(L.inv()) >= 0

        Qi = Q.inv()
        for i in range(D):
            for j in range(i + 1, D):
                assert v2(Q[i, j]) >= -(j - i)
                assert v2(Qi[i, j]) >= -(j - i)
        assert min_v(2 ** (D - 1) * Qi) >= 0
        assert min_v(2 ** (2 * D - 2) * T.inv()) >= 0
        assert min_v(Qi) == -v2(factorial(D - 1))

    print("PASS: Note 1873 finite exact Pascal-LDU audits")


if __name__ == "__main__":
    main()
