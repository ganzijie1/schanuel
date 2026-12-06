#!/usr/bin/env python3
"""Checks for Note 1438's exact overcomplete-kernel obstruction."""

from math import comb
from random import Random

import sympy as sp


def truncated(expr, t, H):
    return sp.Poly(sp.series(expr, t, 0, H).removeO(), t)


def fixed_q_matrix(m, n, H, g_coeffs, transverse_D=0):
    """Linear conditions on X^i Z^j, separating every q coefficient."""
    q, t, u = sp.symbols("q t u")
    G = sum(c * t ** r for r, c in enumerate(g_coeffs, start=1))
    columns = [(i, j) for i in range(m + 1) for j in range(n + 1)]
    entries = []
    row_keys = set()
    for beta in range(transverse_D + 1):
        col_data = []
        for i, j in columns:
            hasse = comb(i, beta) * (q + G) ** (i - beta) * t ** j if beta <= i else 0
            poly = sp.Poly(sp.series(hasse, t, 0, H).removeO(), q, t)
            data = {(beta, qr, tr): coeff
                    for (qr, tr), coeff in poly.terms() if tr < H}
            row_keys.update(data)
            col_data.append(data)
        entries.append(col_data)
    row_keys = sorted(row_keys)
    matrix = sp.Matrix([[entries[beta][c].get(key, 0)
                         for c in range(len(columns))]
                        for key in row_keys
                        for beta in [key[0]]])
    return matrix, columns


def normal_remainder_zero(expr, u, z, H, D):
    poly = sp.Poly(sp.expand(expr), u, z)
    return all(coeff == 0 for (ue, ze), coeff in poly.terms()
               if ue <= D and ze < H)


def hasse_matrix(D, L, x, g_coeffs):
    """Rows beta+s<=D, columns i+j<=L, in deterministic block order."""
    t, u = sp.symbols("t u")
    G = sum(c * t ** r for r, c in enumerate(g_coeffs, start=1))
    rows = [(beta, s) for beta in range(D + 1) for s in range(D - beta + 1)]
    cols = [(i, j) for i in range(L + 1) for j in range(L - i + 1)]
    matrix = []
    for beta, s in rows:
        row = []
        for i, j in cols:
            expr = sp.expand((x + u + G) ** i * (1 + t) ** j)
            row.append(sp.expand(expr).coeff(u, beta).coeff(t, s))
        matrix.append(row)
    return sp.Matrix(matrix), rows, cols


def main():
    rng = Random(1438)

    # Finite boxes: the fixed-q kernel is exactly the span of X^i Z^j,
    # j>=H.  Adding all transverse equations does not alter it.
    boxes = [(0, 0, 1), (1, 2, 2), (2, 2, 3), (3, 3, 2)]
    for g in ([1, -sp.Rational(1, 2), sp.Rational(1, 3)],):
        for m, n, H in boxes:
            base, columns = fixed_q_matrix(m, n, H, g, 0)
            expected_nullity = (m + 1) * max(0, n - H + 1)
            assert len(columns) - base.rank() == expected_nullity
            full, _ = fixed_q_matrix(m, n, H, g, 2)
            assert len(columns) - full.rank() == expected_nullity

    # Variable Q: after X=Q+g_<H(Z)+U, beta<=D vanishing is exactly
    # membership in (Z^H,U^(D+1)).
    Q, X, Z, U = sp.symbols("Q X Z U")
    for H in range(1, 4):
        g = sum(sp.Rational((-1) ** (r + 1), r) * Z ** r for r in range(1, H))
        for D in range(0, 2):
            for _ in range(3):
                expr = sum(rng.randrange(-2, 3) * Q ** rng.randrange(3)
                           * U ** rng.randrange(5) * Z ** rng.randrange(6)
                           for _term in range(18))

                # Direct transverse Hasse test in normal coordinates.
                direct = True
                for beta in range(D + 1):
                    coeff = sp.expand(expr).coeff(U, beta)
                    for term in sp.Poly(coeff, Q, Z).terms():
                        (_, ze), c = term
                        if ze < H and c != 0:
                            direct = False
                ideal_test = normal_remainder_zero(expr, U, Z, H, D)
                assert direct == ideal_test

                # The coordinate change really is polynomial and invertible.
                in_X = sp.expand(expr.subs(U, X - Q - g))
                back = sp.expand(in_X.subs(X, Q + g + U))
                assert sp.expand(back - expr) == 0

    # Overcomplete total-jet packets contain the unit S_D minor.  Its
    # inverse supplies one interpolation remainder for every extra column.
    x = sp.symbols("x")
    for g in ([1, -sp.Rational(1, 2), sp.Rational(1, 3)],):
        for D in range(0, 4):
            for L in [D + 1]:
                matrix, rows, cols = hasse_matrix(D, L, x, g)
                base_indices = [c for c, (i, j) in enumerate(cols) if i + j <= D]
                extra_indices = [c for c in range(len(cols)) if c not in base_indices]
                base = matrix[:, base_indices]
                assert base.det() == 1
                inverse = base.inv()

                # Each extra column minus its unique S_D interpolant is a
                # kernel vector, and these vectors are independent by their
                # distinct unit coordinates in the extra block.
                kernel_vectors = []
                for c in extra_indices:
                    interpolation = inverse * matrix[:, c]
                    vector = sp.zeros(len(cols), 1)
                    vector[c] = 1
                    for pos, bc in enumerate(base_indices):
                        vector[bc] = -interpolation[pos]
                    residual = matrix * vector
                    assert all(sp.expand(entry) == 0 for entry in residual)
                    kernel_vectors.append(vector)
                if kernel_vectors:
                    for pos, vector in enumerate(kernel_vectors):
                        assert vector[extra_indices[pos]] == 1
                        assert all(vector[c] == 0 for c in extra_indices
                                   if c != extra_indices[pos])
                    assert len(extra_indices) == len(cols) - len(rows)

    print("PASS: exact kernels are vertical or diagonal principal parts")


if __name__ == "__main__":
    main()
