#!/usr/bin/env python3
"""Exact audits for the all-D identities in Note 1878."""

from math import comb, factorial
import sympy as sp


def v2(n):
    n = abs(int(n))
    ans = 0
    while n and n % 2 == 0:
        n //= 2
        ans += 1
    return ans


def stirling2(n, r):
    return sum((-1) ** (r-k) * comb(r, k) * k ** n
               for k in range(r+1)) // factorial(r)


def derivative_data(N):
    a = [0] * N
    for n in range(N-1):
        a[n+1] = (-1) ** n + 2 * sum(
            comb(n, k) * (-1) ** (n-k) * a[k]
            for k in range(n+1))
    b2 = [sum(comb(n, k) * a[k] * a[n-k]
              for k in range(n+1)) // 2 for n in range(N)]
    return a, b2


def mixed_matrix(D, k, actual=True):
    N = 2 * D + k
    if actual:
        a, b2 = derivative_data(N)
    else:
        a = [0] + [(-1) ** (n-1) for n in range(1, N)]
        b2 = [0] * N
        for n in range(1, N):
            b2[n] = (-1) ** n * (2 ** n - 2) // 2
    K = sp.zeros(N)
    for n in range(N):
        for j in range(D):
            K[n, j] = int(n == j)
            if n >= j:
                K[n, D+j] = comb(n, j) * a[n-j]
        for j in range(k):
            if n >= j:
                K[n, 2*D+j] = comb(n, j) * b2[n-j]
    return K


def main():
    N = 32
    a, b2 = derivative_data(N)
    for n in range(1, N):
        assert a[n] == sum(2 ** (r-1) * (-1) ** (n+r) * stirling2(n, r)
                           for r in range(1, n+1))
        assert b2[n] == sum(2 ** (r-2) * (2 ** (r-1)-1) *
                            (-1) ** (n+r) * stirling2(n, r)
                            for r in range(2, n+1))

    # The loop range merely audits instances of the symbolic formula
    # v2(d_r)=r-2 and the resulting triangular Ferrers packet.
    for D in range(1, 25):
        rs = list(range(2, D+2))
        H = sp.zeros(D)
        for i, ri in enumerate(rs):
            di = 2 ** (ri-2) * (2 ** (ri-1)-1)
            assert v2(di) == ri-2
            for j, rj in enumerate(rs):
                if ri >= rj:
                    H[i, j] = sp.Rational(di, 2 ** (rj-2))
                    assert v2(H[i, j]) == ri-rj
        assert H.det() % 2 == 1
        assert H.applyfunc(lambda x: int(x) % 2) == sp.eye(D)

    # Finite audit of the mixed-(D,D,k) block identity and its confluent
    # valuation.  The note's determinant factorization is symbolic.
    for D in range(1, 8):
        full = mixed_matrix(D, D, actual=True)
        tail = full[D:, D:]
        A = tail[:D, :D]
        B = tail[:D, D:]
        C = tail[D:, :D]
        E = tail[D:, D:]
        T = E - C * A.inv() * B
        for k in range(D+1):
            M = mixed_matrix(D, k, actual=True)
            assert M.det() == A.det() * T[:k, :k].det()
            G = mixed_matrix(D, k, actual=False)
            assert v2(G.det()) == k * (D-1)

    print("PASS: Note 1878 formal Ferrers boundary identities")


if __name__ == "__main__":
    main()
