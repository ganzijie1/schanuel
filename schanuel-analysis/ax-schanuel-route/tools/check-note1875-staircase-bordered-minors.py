#!/usr/bin/env python3
"""Finite audits for Note 1875; bordered congruences remain all-D targets."""

from math import comb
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
    b = [sum(comb(n, k) * a[k] * a[n-k]
             for k in range(n + 1)) for n in range(N)]
    F = sp.Matrix(2*D, D, lambda r, j:
                  comb(D+r, j) * a[D+r-j])
    G = sp.Matrix(2*D, D, lambda r, j:
                  sp.Rational(comb(D+r, j) * b[D+r-j], 2))
    A, B, C, E = F[:D, :], G[:D, :], F[D:, :], G[D:, :]
    return E - C * A.inv() * B


def main():
    for D in range(1, 21):
        T = actual_tail(D)
        C = sp.diag(*[2 ** (D-1-j) for j in range(D)])
        Z = T * C.inv()
        L, R, perm = Z.LUdecomposition()
        assert not perm
        P = sp.diag(*[R[i, i] for i in range(D)])
        U = P.inv() * R
        assert Z == L * P * U
        assert all(v2(P[i, i]) == i for i in range(D))
        assert all(v2(x) >= 0 for x in L if x)
        assert all(v2(x) >= 0 for x in U if x)

        # Direct determinant packets are more expensive than their exactly
        # equivalent LDU ratios, so audit them on a modest explicit range.
        if D <= 10:
            for k in range(1, D+1):
                delta = Z[:k, :k].det()
                assert v2(delta) == k*(k-1)//2
            for k in range(D):
                target = k*(k+1)//2
                rows0 = list(range(k))
                cols0 = list(range(k))
                for i in range(k+1, D):
                    bm = Z.extract(rows0 + [i], cols0 + [k]).det()
                    assert v2(bm) >= target
                for j in range(k+1, D):
                    bp = Z.extract(rows0 + [k], cols0 + [j]).det()
                    assert v2(bp) >= target

    print("PASS: Note 1875 staircase and bordered-minor audits through D=20")


if __name__ == "__main__":
    main()
