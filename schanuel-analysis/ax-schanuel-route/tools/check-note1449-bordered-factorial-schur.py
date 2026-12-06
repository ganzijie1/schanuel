#!/usr/bin/env python3
"""Small-D checks for the bordered factorial-Schur analysis in Note 1449."""

from itertools import combinations

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def valuation(n, prime):
    n = abs(int(n))
    if n == 0:
        return 10**9
    out = 0
    while n % prime == 0:
        n //= prime
        out += 1
    return out


def selected_degrees(D):
    L = D + 1
    return sorted(i * L + j for i in range(D + 1)
                  for j in range(D + 1 - i))


def falling(x, k):
    return sp.prod(x - a for a in range(k))


def falling_coordinates(poly, x, N):
    work = sp.Poly(sp.expand(poly), x, domain=ZZ)
    answer = [0] * N
    for r in range(N - 1, -1, -1):
        coefficient = int(work.nth(r))
        answer[r] = coefficient
        if coefficient:
            work = sp.Poly(work.as_expr() - coefficient * falling(x, r),
                           x, domain=ZZ)
    assert work.is_zero
    return answer


def remainder_matrix(D):
    x = sp.symbols("x")
    multiplicities = [D - q + 1 for q in range(D + 1)]
    modulus = sp.prod((x - q) ** multiplicities[q] for q in range(D + 1))
    N = sum(multiplicities)
    columns = []
    for k in selected_degrees(D):
        rem = sp.rem(falling(x, k), modulus, domain=ZZ)
        columns.append(falling_coordinates(rem, x, N))
    return sp.Matrix(N, N, lambda r, c: columns[c][r])


def jacobi_value(C, X, Y, Q, prime):
    smith = smith_normal_form(C, domain=ZZ)
    # This helper is used only after C is already diagonal in the random test.
    assert C == smith or C == -smith
    alpha = [valuation(C[i, i], prime) for i in range(C.rows)]
    A = sum(alpha)
    value = prime**A * int(Q.det())
    for i, ai in enumerate(alpha):
        xi = X[i, :]
        yi = Y[:, i]
        value -= prime ** (A - ai) * int((xi * Q.adjugate() * yi)[0])
    for i, j in combinations(range(C.rows), 2):
        yminor = Y[:, [i, j]].det()
        xminor = X[[i, j], :].det()
        value += prime ** (A - alpha[i] - alpha[j]) * int(yminor * xminor)
    return int(value)


def content_valuation(matrix, prime):
    entries = [int(z) for z in matrix if z != 0]
    return min(valuation(z, prime) for z in entries) if entries else 10**9


def main():
    expected = {1: 1, 2: 11, 3: 2030316}
    matrices = {}
    for D, psi in expected.items():
        C = remainder_matrix(D)
        matrices[D] = C
        assert abs(int(C.det())) == psi
        assert C[:, 0] == sp.eye(C.rows)[:, 0]

    # Exact Jacobi formula on diagonal Smith test matrices.
    for prime, alpha in [(2, [0, 1, 3]), (3, [1, 2, 2])]:
        C = sp.diag(*(prime**a for a in alpha))
        X = sp.Matrix([[1, 2], [prime, -1], [3, prime**2]])
        Y = sp.Matrix([[2, prime, 1], [-1, 3, prime]])
        Q = sp.Matrix([[prime**2, -1], [0, prime]])
        bordered = C.row_join(X).col_join(Y.row_join(Q))
        assert int(bordered.det()) == jacobi_value(C, X, Y, Q, prime)

    # Smith interlacing: partial determinantal lengths of the border do not
    # exceed those of the principal C block.
    C = sp.diag(2, 4, 8)
    X = sp.Matrix([[1, 0], [0, 2], [1, 1]])
    Y = sp.Matrix([[0, 1, 0], [1, 0, 1]])
    Q = sp.Matrix([[2, -1], [0, 4]])
    bordered = C.row_join(X).col_join(Y.row_join(Q))
    S = smith_normal_form(bordered, domain=ZZ)
    gamma = sorted(valuation(S[i, i], 2) for i in range(S.rows))
    alpha = [1, 2, 3]
    for k in range(1, C.rows + 1):
        assert sum(gamma[:k]) <= sum(alpha[:k])

    # Actual C_D counterexample: arbitrary extra H, fixed local X/Y contents.
    prime, r, s = 2, 1, 2
    for D in [1, 2, 3]:
        C = matrices[D]
        A = valuation(C.det(), prime)
        observed_contents = set()
        for H in [1, 2, 3, 5]:
            aH = prime**s * (1 - prime**H)
            X = sp.zeros(C.rows, 2)
            X[:, 0] = C[:, 0] * aH
            Y = sp.zeros(2, C.rows)
            Y[0, 0] = 1
            Q = sp.Matrix([[prime**s, -1], [0, prime**r]])
            bordered = C.row_join(X).col_join(Y.row_join(Q))
            assert valuation(bordered.det(), prime) == A + r + s + H
            observed_contents.add((content_valuation(X, prime),
                                   content_valuation(Y, prime)))
        assert observed_contents == {(s, 0)}

    print("canonical C_D determinants verified for D=1,2,3")
    print("bordered Jacobi formula agrees with direct determinants")
    print("Smith partial lengths satisfy principal-submatrix interlacing")
    print("arbitrary Schur valuation occurs with fixed local X/Y contents")


if __name__ == "__main__":
    main()
