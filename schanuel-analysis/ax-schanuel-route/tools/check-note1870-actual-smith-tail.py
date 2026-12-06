#!/usr/bin/env python3
"""Exact finite audits for Note 1870; no all-D Smith claim is made."""

from math import comb, factorial

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def v2_int(n):
    n = abs(int(n))
    ans = 0
    while n and n % 2 == 0:
        n //= 2
        ans += 1
    return ans


def derivative_data(N):
    a = [0] * N
    for n in range(N - 1):
        a[n + 1] = (-1) ** n + 2 * sum(
            comb(n, k) * (-1) ** (n - k) * a[k]
            for k in range(n + 1)
        )
    b = [sum(comb(n, k) * a[k] * a[n - k]
             for k in range(n + 1)) for n in range(N)]
    return a, b


def actual_matrix(D):
    a, b = derivative_data(3 * D)
    K = sp.zeros(3 * D)
    for n in range(3 * D):
        for j in range(D):
            K[n, j] = int(n == j)
            if n >= j:
                K[n, D + j] = comb(n, j) * a[n - j]
                K[n, 2 * D + j] = comb(n, j) * b[n - j] // 2
    return K, a, b


def degenerate_matrix(D):
    # g^(n)(0)=(-1)^(n-1), n>0; (g^2)^(n)=(-1)^n(2^n-2).
    K = sp.zeros(3 * D)
    for n in range(3 * D):
        for j in range(D):
            K[n, j] = int(n == j)
            if n >= j and n > j:
                m = n - j
                K[n, D + j] = comb(n, j) * (-1) ** (m - 1)
                K[n, 2 * D + j] = (comb(n, j) *
                                     (-1) ** m * (2 ** m - 2) // 2)
    return K


def smith_v2(M):
    den = 1
    for x in M:
        den = sp.ilcm(den, sp.denom(x))
    assert den % 2 == 1
    S = smith_normal_form(M * den, domain=ZZ)
    return sorted(v2_int(S[i, i]) for i in range(S.rows))


def main():
    for D in range(1, 11):
        K, a, b = actual_matrix(D)
        assert all(x % 2 == 0 for x in b)
        N = K[D:, D:]
        A, B2 = N[:D, :D], N[:D, D:]
        C, E2 = N[D:, :D], N[D:, D:]
        assert int(A.det()) % 2 == 1
        T = E2 - C * A.inv() * B2

        # Exact Schur determinant and residual-tail identities.
        assert sp.factor(N.det() - A.det() * T.det()) == 0
        for j in range(D):
            x = A.inv() * B2[:, j]
            assert A * x - B2[:, j] == sp.zeros(D, 1)
            assert C * x - E2[:, j] == -T[:, j]

        actual = smith_v2(K)
        # Direct rational-tail Smith reduction is substantially more
        # expensive; audit it on the modest range and audit the integral
        # full matrix through D=10.
        if D <= 6:
            tail = smith_v2(T)
            assert actual == sorted([0] * (2 * D) + tail)
        assert actual == smith_v2(degenerate_matrix(D))
        assert max(actual) == D - 1 + v2_int(factorial(D - 1))

    print("PASS: Note 1870 exact tail reduction and finite Smith audits")


if __name__ == "__main__":
    main()
