#!/usr/bin/env python3
"""Exact checks for ROY-LINEAR-PRIME-FILTERED-TRIANGULAR-LOWERING-AUDIT.md."""

from itertools import product
from math import gcd, lcm

import sympy as sp


X, Z, W = sp.symbols("X Z W")


def dzw(f):
    return sp.expand(sp.diff(f, Z) + W * sp.diff(f, W))


def dzw_power(f, k):
    for _ in range(k):
        f = dzw(f)
    return sp.expand(f)


def coeff_vector(f, degree):
    p = sp.Poly(sp.expand(f), X)
    return sp.Matrix([p.coeff_monomial(X**r) for r in range(degree + 1)])


def build_record(alpha, beta, coeffs, M=3, K=2, H=2, A=3, J=2):
    P = sum(
        coeffs[i][j] * Z**i * W**j
        for i in range(A + 1)
        for j in range(J + 1)
    )
    labels = list(product(range(M), range(K + 1), range(H + 1), range(A + 1)))
    pos = {x: i for i, x in enumerate(labels)}
    degree = H + A

    cols = []
    for m, k, n, a in labels:
        cm = m * beta + alpha
        f = dzw_power(sp.diff(P, Z, a), k)
        f = sp.expand(X**n * f.subs({Z: cm * X, W: 3 * 2**m}))
        cols.append(coeff_vector(f, degree))
    Phi = sp.Matrix.hstack(*cols)

    L = sp.zeros(len(labels))
    for x, j in pos.items():
        m, k, n, a = x
        if n:
            L[pos[m, k, n - 1, a], j] += n
        if a < A:
            L[pos[m, k, n, a + 1], j] += m * beta + alpha

    LT = sp.zeros(degree + 1)
    for r in range(1, degree + 1):
        LT[r - 1, r] = r
    assert LT * Phi == Phi * L
    return labels, pos, Phi, L, LT


def check_filtered_triangle(alpha, beta, coeffs):
    A = 3
    labels, pos, Phi, L, LT = build_record(alpha, beta, coeffs, A=A)
    c_indices = [pos[m, k, 0, A] for m in range(3) for k in range(3)]
    r_indices = [j for j in range(len(labels)) if j not in c_indices]

    # C is killed by tangent lowering and maps to pure constants.
    assert L[:, c_indices] == sp.zeros(L.rows, len(c_indices))
    assert Phi[1:, c_indices] == sp.zeros(Phi.rows - 1, len(c_indices))

    delta = L.extract(c_indices, r_indices)
    Abar = L.extract(r_indices, r_indices)
    assert all(int(x) == x for x in Abar)

    expected = {}
    for m in range(3):
        for k in range(3):
            expected[(pos[m, k, 0, A], pos[m, k, 1, A])] = 1
            expected[(pos[m, k, 0, A], pos[m, k, 0, A - 1])] = m * beta + alpha
    for ri, old_row in enumerate(c_indices):
        for cj, old_col in enumerate(r_indices):
            assert delta[ri, cj] == expected.get((old_row, old_col), 0)

    # The associated graded is the literal positive-coefficient endpoint.
    B = Phi.extract(range(1, Phi.rows), r_indices)
    Dbar = LT.extract(range(1, LT.rows), range(1, LT.cols))
    assert Dbar * B == B * Abar

    # Each pure constant has a unit predecessor killed in the quotient.
    rpos = {old: i for i, old in enumerate(r_indices)}
    for m in range(3):
        for k in range(3):
            ei = pos[m, k, 0, A]
            xi = pos[m, k, 1, A]
            assert L[:, xi] == sp.eye(L.rows)[:, ei]
            ce = Phi[0, ei]
            assert ce != 0
            expected_x = sp.zeros(Phi.rows, 1)
            expected_x[1, 0] = ce
            assert Phi[:, xi] == expected_x
            assert Phi[:, ei] != sp.zeros(Phi.rows, 1)
            assert Abar[:, rpos[xi]] == sp.zeros(Abar.rows, 1)
            assert delta[c_indices.index(ei), rpos[xi]] == 1

    # K/K0 has rank one, and every unit chain realizes its nonzero
    # connecting class.  This is the intrinsic stable-lift obstruction.
    Bfull = Phi[1:, :]
    assert Phi.rank() == Bfull.rank() + 1

    # Jet shift preserves C and its coordinate complement and commutes with L
    # away from the declared upper-jet face.
    Jshift = sp.zeros(len(labels))
    for x, j in pos.items():
        m, k, n, a = x
        if k < 2:
            Jshift[pos[m, k + 1, n, a], j] = 1
    assert Jshift.extract(r_indices, c_indices) == sp.zeros(len(r_indices), len(c_indices))
    assert Jshift.extract(c_indices, r_indices) == sp.zeros(len(c_indices), len(r_indices))
    assert Jshift * L == L * Jshift

    return labels, pos, Phi, L, LT, c_indices


def check_localized_triangular_ski(alpha, beta, coeffs):
    labels, pos, Phi, L, LT, c_indices = check_filtered_triangle(alpha, beta, coeffs)
    # Deterministically choose the first nonzero k=0 pure constant column.
    candidates = [pos[m, 0, 0, 3] for m in range(3)]
    e = next(j for j in candidates if Phi[0, j] != 0)
    ce = int(Phi[0, e])
    others = [j for j in range(Phi.cols) if j != e]

    # Source basis columns: e, then f_j=e_j-c_j/c_e e.
    S = sp.zeros(Phi.cols)
    S[e, 0] = 1
    for new_col, old_col in enumerate(others, start=1):
        S[old_col, new_col] = 1
        S[e, new_col] = -sp.Rational(Phi[0, old_col], ce)
    assert abs(sp.det(S)) == 1
    Mnew = Phi * S
    Lnew = S.inv() * L * S
    assert Mnew[0, 0] == ce
    assert Mnew[1:, 0] == sp.zeros(Phi.rows - 1, 1)
    assert Mnew[0, 1:] == sp.zeros(1, Phi.cols - 1)
    assert Lnew[:, 0] == sp.zeros(Phi.cols, 1)

    Ae = Lnew[1:, 1:]
    literal_delete = L.extract(others, others)
    assert Ae == literal_delete
    assert all(sp.denom(x) == 1 for x in Ae)

    delta = Lnew[0, 1:]
    B = Mnew[1:, 1:]
    d1 = LT[0, 1:]
    Dbar = LT[1:, 1:]
    assert ce * delta == d1 * B
    assert Dbar * B == B * Ae

    den = 1
    for x in delta:
        den = lcm(den, int(sp.denom(x)))
    numerators = [int(x) for x in d1 * B]
    formula = 1
    for z in numerators:
        formula = lcm(formula, abs(ce) // gcd(abs(ce), abs(z)))
    assert den == formula
    assert abs(ce) % den == 0


def main():
    samples = [
        (1, 1, [[1, -1, 2], [0, 2, 1], [3, -2, 1], [1, 1, -1]]),
        (2, 3, [[-1, 2, 0], [2, 1, -2], [1, 0, 3], [2, -1, 1]]),
        (-2, 5, [[2, 0, 1], [-1, 3, 1], [0, 2, -1], [1, 2, 1]]),
    ]
    for alpha, beta, coeffs in samples:
        assert gcd(abs(alpha), abs(beta)) == 1
        check_localized_triangular_ski(alpha, beta, coeffs)
    print("roy linear-prime filtered triangular lowering: all exact checks passed")


if __name__ == "__main__":
    main()
