#!/usr/bin/env python3
"""Exact checks for Note 1908; the all-order Dwork congruence is open."""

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


def scalar_data(D, k):
    size = 2 * D + k
    stirling = stirling1_table(size)

    def b(r, j):
        return basis_column(size, r, j, stirling)

    zero = sp.zeros(size, 1)
    K0 = sp.Matrix.hstack(*(
        [b(0, j) for j in range(D)]
        + [b(1, j) for j in range(D)]
        + [b(2, j) for j in range(k)]
    ))
    K1 = sp.Matrix.hstack(*(
        [zero for _ in range(D)]
        + [b(2, j) for j in range(D)]
        + [2 * b(3, j) for j in range(k)]
    ))
    K2 = sp.Matrix.hstack(*(
        [zero for _ in range(D)]
        + [2 * b(3, j) for j in range(D)]
        + [6 * b(4, j) for j in range(k)]
    ))
    A1 = K0.inv() * K1
    A2 = K0.inv() * K2
    r = sp.trace(A1)
    L = sp.expand(sp.trace(A2 - A1 * A1))
    Q = sp.expand(L + r**2)
    return r, L, Q


def first_packet_formula(D, k):
    H1 = sp.Rational(3 * k, 2) - sp.Rational(3**D, 2) * sum(
        (k - j) * comb(D, j) * (-sp.Rational(2, 3)) ** j
        for j in range(k)
    )
    return sp.cancel(H1 / 3)


def main():
    for D in range(1, 10):
        for k in range(1, D + 1):
            r, L, Q = scalar_data(D, k)
            assert r == first_packet_formula(D, k)
            assert r.q == 1
            assert L.q == 1                       # finite evidence for HD
            assert Q == L + r**2
            expected = 0 if k == D else D % 2
            assert int(L) % 2 == expected

            # Audit the scalar Dwork quotient through degree two.
            f = 1 + r * t + sp.Rational(Q, 2) * t**2
            quotient = sp.series(f**2 / f.subs(t, 2 * t), t, 0, 3)
            assert sp.expand(quotient.removeO()).coeff(t, 1) == 0
            assert sp.expand(quotient.removeO()).coeff(t, 2) == -L

    print("PASS: Note 1908 scalar Dwork cumulant and finite parity")


if __name__ == "__main__":
    main()
