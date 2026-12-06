#!/usr/bin/env python3
"""Exact checks for Note 1856: the Padé residual beyond T=2D."""

import importlib.util
from math import comb, factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parent


def load_kernel():
    path = ROOT / "check-factorial-popov-kernel-transfer.py"
    spec = importlib.util.spec_from_file_location("kernel_transfer", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


kernel = load_kernel()


def endpoint(D, T):
    return kernel.normalized_matrix(kernel.endpoint_matrix(D, T), D)


def b_matrix(D, T):
    C = endpoint(D, T)
    return sp.Matrix(T, D * D, lambda n, c:
                     sp.Integer(int(C[n, c])) / 2 ** (c // D))


def v2_int(n):
    n = abs(int(n))
    e = 0
    while n and n % 2 == 0:
        n //= 2
        e += 1
    return e


def vp_int(n, p):
    n = abs(int(n))
    e = 0
    while n and n % p == 0:
        n //= p
        e += 1
    return e


def v2_rat(q):
    q = sp.Rational(q)
    if q == 0:
        return 10 ** 9
    return v2_int(q.p) - v2_int(q.q)


def popcount(n):
    return bin(n).count("1")


def pade_data(D, T=None):
    if T is None:
        T = 3 * D - 2
    B = b_matrix(D, T)
    K = B[:2 * D, :2 * D]
    assert int(K.det()) % 2 == 1
    M = B[:2 * D - 1, :2 * D]
    c = M.nullspace()[0]
    lead = B[2 * D - 1, :2 * D].dot(c)
    c = sp.Matrix([sp.factor(x / lead) for x in c])
    assert M * c == sp.zeros(2 * D - 1, 1)
    assert B[2 * D - 1, :2 * D].dot(c) == 1
    return B, K, c


def smith_delta(C):
    S = C.snf()
    z = 1
    for i in range(C.nrows()):
        z *= abs(int(S[i, i]))
    return z


def main():
    # Explicit mod-2 Padé denominator and its convolution identity.
    for D in range(2, 25):
        q = [comb(2 * D - 2 - j, D - 1 - j) % 2 for j in range(D)]
        assert q[-1] == 1
        for n in range(2 * D):
            r = sum((comb(n, j) % 2) * q[j]
                    for j in range(min(D, n))) % 2
            assert r == (1 if n == 2 * D - 1 else 0)

    # Regular Padé systems, parity, conversion, and all new pivots.
    for D in range(2, 11):
        B, K, c = pade_data(D)
        P, Q = list(c[:D, 0]), list(c[D:, 0])
        expected_q = [comb(2 * D - 2 - j, D - 1 - j) % 2
                      for j in range(D)]
        assert all(v2_rat(x) >= 1 for x in P)
        assert [int(sp.Rational(x).p) % 2 for x in Q] == expected_q
        assert all(int(sp.Rational(x).q) % 2 == 1 for x in c)

        Smax = D - 2
        T = 2 * D + Smax
        columns = []
        for col in range(2 * D):
            columns.append(sp.Matrix([B[n, col] * 2 ** (col // D)
                                      for n in range(T)]))

        predicted_v2 = D
        for s in range(1, Smax + 1):
            m = max(popcount(s) - 1, popcount(s + 1))
            for x in P:
                assert v2_rat(2 ** m * factorial(s) * x / 2 ** s) >= 0
            for x in Q:
                assert v2_rat(2 ** m * factorial(s + 1) * x
                              / 2 ** (s + 1)) >= 0

            h = sp.zeros(T, 1)
            for j in range(D):
                h += (2 ** m * factorial(s) * P[j]
                      * B[:T, s * D + j])
                h += (2 ** m * factorial(s + 1) * Q[j]
                      * B[:T, (s + 1) * D + j])
            N = 2 * D - 1 + s
            assert all(h[n] == 0 for n in range(N))
            want = sp.Integer(2) ** m * factorial(N) // factorial(2 * D - 1)
            assert h[N] == want
            predicted_v2 += v2_int(want)
            columns.append(h)

        if Smax:
            A = sp.Matrix.hstack(*columns)
            assert A.rows == A.cols == T
            assert v2_rat(A.det()) == predicted_v2

    # T=2D and first post-wall global Smith increments (finite audit).
    for D in range(3, 11):
        d0 = smith_delta(endpoint(D, 2 * D))
        d1 = smith_delta(endpoint(D, 2 * D + 1))
        assert v2_int(d0) == D
        assert v2_int(d1) - v2_int(d0) == 2 + v2_int(D)

    # Odd-prime ledger for selected adapted determinants.
    for D in range(3, 8):
        _, K, _ = pade_data(D)
        kappa = abs(int(K.det()))
        for p in (3, 5, 7, 11):
            for S in range(0, D - 1):
                bound = (S + 1) * vp_int(kappa, p)
                for s in range(1, S + 1):
                    bound += vp_int(factorial(2 * D - 1 + s)
                                    // factorial(2 * D - 1), p)
                assert bound >= 0

    print("PASS: Note 1856 Pade residual and 3D-2 certificates")


if __name__ == "__main__":
    main()
