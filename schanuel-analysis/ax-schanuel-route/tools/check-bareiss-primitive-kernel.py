#!/usr/bin/env python3
"""Exact checks for Note 1680."""

import sympy as sp

X = sp.symbols("X")


def orbit_matrix(S, T, cols, alpha, b):
    return sp.Matrix([
        [(i + j * alpha) ** t * b ** (i * n) * X ** (j * n)
         for i, j in cols]
        for n in range(S) for t in range(T)
    ])


def cofactors(A):
    return [sp.factor((-1) ** u * A[:, [v for v in range(A.cols) if v != u]].det())
            for u in range(A.cols)]


def bareiss_no_pivot(M):
    A = [[sp.expand(M[i, j]) for j in range(M.cols)] for i in range(M.rows)]
    previous = sp.Integer(1)
    for k in range(M.rows - 1):
        pivot = A[k][k]
        assert pivot != 0
        for i in range(k + 1, M.rows):
            for j in range(k + 1, M.cols):
                numerator = sp.expand(pivot * A[i][j] - A[i][k] * A[k][j])
                quotient = sp.cancel(numerator / previous)
                assert sp.expand(quotient * previous - numerator) == 0
                # Exact in QQ[X]: a nonzero rational denominator is a unit.
                assert sp.degree(sp.denom(quotient), X) == 0
                A[i][j] = quotient
        previous = pivot
    return sp.factor(A[-1][-1])


def check_all_deleted_bareiss(A):
    cs = cofactors(A)
    for u in range(A.cols):
        B = A[:, [v for v in range(A.cols) if v != u]]
        got = bareiss_no_pivot(B)
        assert sp.expand(got - B.det()) == 0
        assert sp.expand(cs[u] - (-1) ** u * got) == 0
    return cs


def projective_bit_height(polys):
    coeffs = []
    for value in polys:
        coeffs.extend(sp.Poly(value, X, domain=sp.QQ).all_coeffs())
    scale = next(c for c in coeffs if c)
    coeffs = [sp.cancel(c / scale) for c in coeffs]
    return max(max(abs(int(sp.numer(c))).bit_length(),
                   abs(int(sp.denom(c))).bit_length())
               for c in coeffs if c)


def check_column_normalization():
    a, b, c, d, e, f = sp.symbols("a b c d e f")
    f0, f1, f2 = sp.symbols("f0 f1 f2", nonzero=True)
    H = sp.Matrix([[a, b, c], [d, e, f]])
    A = H * sp.diag(f0, f1, f2)
    ch, ca = cofactors(H), cofactors(A)
    factors = [f0, f1, f2]
    total = f0 * f1 * f2
    for u in range(3):
        assert sp.expand(ca[u] - total / factors[u] * ch[u]) == 0


def check_two_centres():
    heights = []
    for T in range(1, 5):
        cols = [(i, 0) for i in range(T + 1)] + [(i, 1) for i in range(T)]
        A = orbit_matrix(2, T, cols, sp.Rational(2, 7), 3)
        cs = check_all_deleted_bareiss(A)
        g = sp.factor(sp.gcd_list(cs))
        assert sp.degree(g, X) == 0
        primitive = [sp.cancel(v / g) for v in cs]
        assert max(sp.degree(v, X) for v in primitive) == T
        heights.append(projective_bit_height(primitive))
    assert heights == [2, 10, 21, 34]


def monic(value):
    poly = sp.Poly(value, X)
    return sp.expand(value / poly.LC())


def check_three_centres():
    cases = [
        (1, [(0, 0), (0, 1), (1, 0), (1, 1)], X - 1, 2),
        (2, [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0)],
         2 * X * (X - 1), 8),
    ]
    for T, cols, expected_gcd, expected_degree in cases:
        A = orbit_matrix(3, T, cols, 5, 2)
        cs = check_all_deleted_bareiss(A)
        g = sp.factor(sp.gcd_list(cs))
        assert sp.expand(monic(g) - monic(expected_gcd)) == 0
        assert max(sp.degree(sp.cancel(v / g), X) for v in cs) == expected_degree


def main():
    check_column_normalization()
    check_two_centres()
    check_three_centres()
    print("Note 1680 checks passed: Bareiss, normalization, and primitive ledgers.")


if __name__ == "__main__":
    main()
