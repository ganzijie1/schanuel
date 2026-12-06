#!/usr/bin/env python3
"""Exact checks for Note 1853."""

import importlib.util
from math import comb, factorial
from pathlib import Path

import sympy as sp
from flint import fmpz_mat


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


def subdet(C, rows, cols):
    M = fmpz_mat(len(rows), len(cols),
                 [C[i, j] for i in rows for j in cols])
    return int(M.det())


def valuation(n, p):
    n = abs(n)
    e = 0
    while n and n % p == 0:
        n //= p
        e += 1
    return e


def smith_delta(C):
    S = C.snf()
    z = 1
    for k in range(C.nrows()):
        z *= abs(int(S[k, k]))
    return z


def double_factorial_odd(n):
    if n <= 0:
        return 1
    z = 1
    for k in range(n, 0, -2):
        z *= k
    return z


def main():
    V = sp.symbols("V")
    f = (sp.exp(2*(1-sp.exp(-V))) - 1) / 2
    f_series = sp.series(f, V, 0, 10).removeO().expand()
    A_series = (f_series - V).expand()

    # (3.1), and A''(0)=1.
    for n in range(1, 25):
        derivative = sum(
            2**(m-1) * (-1)**(m+n)
            * int(sp.functions.combinatorial.numbers.stirling(n, m, kind=2))
            for m in range(1, n+1)
        )
        assert derivative % 2 == 1
    assert factorial(2) * A_series.coeff(V, 2) == 1

    # Consecutive Pascal minors.
    for D in range(1, 16):
        for r in range(0, D):
            P = sp.Matrix(r, r, lambda q, j: comb(D+q, j))
            assert int(P.det()) == 1

    # Named i=0,1 minor has exact valuation r.
    for D, r in [(2, 1), (3, 1), (3, 2), (4, 3), (6, 5)]:
        T = D+r
        C = endpoint(D, T)
        cols = list(range(D)) + [D+j for j in range(r)]
        z = subdet(C, list(range(T)), cols)
        assert z != 0 and valuation(z, 2) == r

    # Selected full Smith audits of formula (1.3).
    for D, T in [(2, 3), (3, 4), (3, 5), (4, 7), (5, 9), (6, 11)]:
        delta = smith_delta(endpoint(D, T))
        assert valuation(delta, 2) == max(0, T-D)

    # Adapted columns, exact leading derivatives, and triangular determinant.
    for T in range(1, 9):
        gs = []
        diagonal = []
        for n in range(T):
            k, eps = divmod(n, 2)
            g = sp.series(A_series**k / factorial(k) * V**eps,
                          V, 0, T).removeO().expand()
            gs.append(g)
            want = double_factorial_odd(2*k-1 if eps == 0 else 2*k+1)
            got = factorial(n) * g.coeff(V, n)
            assert got == want
            diagonal.append(want)
        J = sp.Matrix(T, T,
                      lambda n, j: factorial(n) * gs[j].coeff(V, n))
        assert int(J.det()) == sp.prod(diagonal)
        assert int(J.det()) % 2 == 1

    # Direct audit of the integral expansion (4.4).
    for k in range(4):
        for eps in (0, 1):
            lhs = sp.expand((f_series-V)**k / factorial(k) * V**eps)
            rhs = 0
            for a in range(k+1):
                j = k-a+eps
                rhs += ((-1)**(k-a) * comb(j, eps)
                        * f_series**a / factorial(a)
                        * V**j / factorial(j))
            assert sp.expand(lhs-rhs) == 0

    print("PASS: Note 1853 exact first-two-layer content checks")


if __name__ == "__main__":
    main()
