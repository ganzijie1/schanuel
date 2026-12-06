#!/usr/bin/env python3
"""Exact audits for Note 1900; HD(D,k) remains an all-order lemma."""

from math import comb

import sympy as sp


t = sp.symbols("t")


def stirling1_table(nmax):
    table = [[0] * (nmax + 1) for _ in range(nmax + 1)]
    table[0][0] = 1
    for n in range(1, nmax + 1):
        for j in range(1, n + 1):
            table[n][j] = table[n - 1][j - 1] + (n - 1) * table[n - 1][j]
    return table


def basis_column(size, r, j, stirling):
    return sp.Matrix([
        0 if n < r else comb(n, r) * stirling[n - r][j]
        for n in range(size)
    ])


def data(D, k):
    size = 2 * D + k
    stirling = stirling1_table(size)
    b = {(r, j): basis_column(size, r, j, stirling)
         for r in range(size + 2) for j in range(D)}

    K0_cols = [b[0, j] for j in range(D)]
    K0_cols += [b[1, j] for j in range(D)]
    K0_cols += [b[2, j] for j in range(k)]
    K1_cols = [sp.zeros(size, 1) for _ in range(D)]
    K1_cols += [b[2, j] for j in range(D)]
    K1_cols += [3 * b[3, j] for j in range(k)]
    K2_cols = [sp.zeros(size, 1) for _ in range(D)]
    K2_cols += [2 * b[3, j] for j in range(D)]
    K2_cols += [14 * b[4, j] for j in range(k)]
    K0 = sp.Matrix.hstack(*K0_cols)
    K1 = sp.Matrix.hstack(*K1_cols)
    K2 = sp.Matrix.hstack(*K2_cols)

    # Last-two-node collision: C_j(t), C'_j(t).
    def C(j):
        return sum((t**r * b[r, j] for r in range(size)), sp.zeros(size, 1))

    collision_cols = [b[0, j] for j in range(D)]
    collision_cols += [C(j) for j in range(D)]
    collision_cols += [sp.diff(C(j), t) for j in range(k)]
    collision = sp.Poly(
        sp.Matrix.hstack(*collision_cols).det(method="domain-ge"), t
    )
    c20 = collision.nth(D + k + 2)

    det0 = K0.det(method="domain-ge")
    A1 = K0.inv() * K1
    A2 = K0.inv() * K2
    jacobi = sp.expand(sp.trace(A2) + sp.trace(A1) ** 2 - sp.trace(A1 * A1))
    p2 = sp.cancel(det0 * jacobi / 2)
    c11 = sp.cancel((p2 - 7 * c20) / 2)
    return det0, p2, c20, c11, jacobi


def v2(n):
    n = abs(int(n))
    if n == 0:
        return 10**9
    answer = 0
    while n % 2 == 0:
        answer += 1
        n //= 2
    return answer


def main():
    expected = {
        (1, 1): (0, 0),
        (2, 1): (-1, 4),
        (2, 2): (8, -16),
        (3, 1): (-2, 44),
        (3, 2): (336, -688),
        (3, 3): (-3072, 6144),
    }
    for D in range(1, 5):
        for k in range(1, D + 1):
            det0, p2, c20, c11, jacobi = data(D, k)
            a = k * (D - 1)
            assert det0 == 2**a
            assert p2 == 7 * c20 + 2 * c11
            assert jacobi == sp.Rational(2 * p2, det0)
            assert v2(c20) >= a - 1          # HD: evidence, not proof
            assert v2(c11) >= a - 2          # generic Ferrers target
            assert sp.Rational(2 * p2, det0).q == 1
            if (D, k) in expected:
                assert (c20, c11) == expected[D, k]

    # The extra horizontal bit is sharp at the first nonautomatic boundary.
    _, _, c20, _, _ = data(3, 1)
    assert c20 == -2 and v2(c20) == 1
    print("PASS: Note 1900 degree-two identities and finite HD evidence")


if __name__ == "__main__":
    main()
