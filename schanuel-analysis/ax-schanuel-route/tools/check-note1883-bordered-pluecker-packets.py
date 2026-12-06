#!/usr/bin/env python3
"""Exact finite audits for Note 1883; no all-D valuation is claimed."""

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


def data(D, actual):
    N = 3*D
    if actual:
        a = [0]*N
        for n in range(N-1):
            a[n+1] = (-1)**n + 2*sum(
                comb(n, k)*(-1)**(n-k)*a[k] for k in range(n+1))
        b2 = [sum(comb(n, k)*a[k]*a[n-k]
                  for k in range(n+1))//2 for n in range(N)]
    else:
        a = [0]+[(-1)**(n-1) for n in range(1, N)]
        b2 = [0]+[(-1)**n*(2**n-2)//2 for n in range(1, N)]
    F = sp.Matrix(2*D, D, lambda r, j: comb(D+r, j)*a[D+r-j])
    G = sp.Matrix(2*D, D, lambda r, j: comb(D+r, j)*b2[D+r-j])
    A, B, C, E = F[:D, :], G[:D, :], F[D:, :], G[D:, :]
    T = E-C*A.inv()*B
    return A, B, C, E, T


def lift(A, B, C, E, I, J):
    top = A.row_join(B[:, J])
    bottom = C[I, :].row_join(E.extract(I, J))
    return top.col_join(bottom).det()


def main():
    for D in range(2, 8):
        for actual in (False, True):
            A, B, C, E, T = data(D, actual)
            for k in range(D):
                Ik = list(range(k+1))
                Jk = list(range(k+1))
                assert lift(A, B, C, E, Ik, Jk) == A.det()*T[:k+1, :k+1].det()
                for i in range(k+1, D):
                    I = list(range(k))+[i]
                    val = lift(A, B, C, E, I, Jk)
                    assert val == A.det()*T.extract(I, Jk).det()
                    if not actual:
                        assert v2(val) >= (k+1)*(D-1)
                for j in range(k+1, D):
                    J = list(range(k))+[j]
                    val = lift(A, B, C, E, Ik, J)
                    assert val == A.det()*T.extract(Ik, J).det()
                    if not actual:
                        assert v2(val) >= (k+1)*(D-1)+k-j

            # Exact DJ packet relation inside T.
            for k in range(D-1):
                delta_k = sp.Integer(1) if k == 0 else T[:k, :k].det()
                delta_next = T[:k+1, :k+1].det()
                for i in range(k+1, D):
                    for j in range(k+1, D):
                        bm = T.extract(list(range(k))+[i], list(range(k+1))).det()
                        bp = T.extract(list(range(k+1)), list(range(k))+[j]).det()
                        db = T.extract(list(range(k))+[i], list(range(k))+[j]).det()
                        xx = T.extract(list(range(k+1))+[i], list(range(k+1))+[j]).det()
                        assert xx*delta_k == delta_next*db-bm*bp

    print("PASS: Note 1883 lifted bordered Pluecker and DJ audits")


if __name__ == "__main__":
    main()
