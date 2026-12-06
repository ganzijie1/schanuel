#!/usr/bin/env python3
"""Small exact Groebner/Smith/principal-parts certificate for Note 1504."""

from __future__ import annotations

from itertools import product
from math import comb

import sympy as sp
from flint import fmpz_mat


x1, x2, y1, y2, z2, u = sp.symbols("x1 x2 y1 y2 z2 u")
variables = (x1, x2, y1, y2)


def delta(poly, i):
    x, y = (x1, y1) if i == 0 else (x2, y2)
    return sp.expand(sp.diff(poly, x) + y * sp.diff(poly, y))


def delta_multi(poly, a, b):
    for _ in range(a):
        poly = delta(poly, 0)
    for _ in range(b):
        poly = delta(poly, 1)
    return sp.expand(poly)


def source_monomials(D):
    ans = []
    for exponents in product(range(D + 1), repeat=4):
        if sum(exponents) <= D:
            ans.append(sp.prod(v ** e for v, e in zip(variables, exponents)))
    return ans


def split_restrict(poly):
    return sp.expand(poly.subs({x1: u, x2: u, y1: 1, y2: 1}))


def coefficient_rows(polys, max_u_degree):
    return [[int(sp.expand(poly).coeff(u, k)) for poly in polys]
            for k in range(max_u_degree + 1)]


def raw_jet_matrix(monomials, T, max_u_degree):
    rows = []
    for total in range(T):
        for a in range(total + 1):
            b = total - a
            rows.extend(coefficient_rows(
                [split_restrict(delta_multi(mon, a, b)) for mon in monomials],
                max_u_degree))
    return fmpz_mat(rows)


def saturated_kernel(A):
    rank = A.rank()
    _, U = A.transpose().hnf(transform=True)
    rows = fmpz_mat([[U[i, j] for j in range(U.ncols())]
                     for i in range(rank, U.nrows())])
    assert A * rows.transpose() == fmpz_mat(A.nrows(), rows.nrows())
    return rows.transpose()


def nonzero_smith(M):
    S = M.snf()
    return [abs(int(S[i, i])) for i in range(M.rank())]


def operator_row(monomials, operator, beta, max_u_degree):
    polys = [split_restrict(delta_multi(operator(mon), beta, 0))
             for mon in monomials]
    return fmpz_mat(coefficient_rows(polys, max_u_degree))


def check_parametric_bezout():
    # g is represented by an independent polynomial symbol here; the exact
    # certificate is z2*q2 - 1 = -z2*f2 + (y2*z2-1).
    g = 1 + x1 + 2 * x1 ** 3
    f2 = y2 - g
    q2 = g
    torus = y2 * z2 - 1
    assert sp.expand(z2 * q2 - 1 - (-z2 * f2 + torus)) == 0
    G = sp.groebner([f2, torus, q2], z2, y2, x1, order="lex")
    assert G.reduce(sp.Integer(1))[1] == 0


def check_split_principal_parts():
    D, T, p = 2, 3, 2
    mons = source_monomials(D)
    jets = raw_jet_matrix(mons, T, D)
    K = saturated_kernel(jets)
    assert K.ncols() == 4
    # A column basis of a saturated sublattice has only unit Smith factors.
    assert nonzero_smith(K) == [1] * K.ncols()

    def partial_x1(poly):
        return sp.diff(poly, x1)

    def corrected(poly):
        numerator = delta_multi(poly, p, 0) - delta(poly, 0) + partial_x1(poly)
        quotient = sp.Poly(numerator / p, *variables)
        assert all(c.q == 1 for c in quotient.coeffs())
        return quotient.as_expr()

    # Residual contact T-p=1: only beta=0.  This is the finite matrix form
    # of partial_x K = p*C K after restriction to V_split.
    E = operator_row(mons, partial_x1, 0, D)
    C = operator_row(mons, corrected, 0, D)
    assert E * K == p * C * K
    assert all(int((E * K)[i, j]) % p == 0
               for i in range((E * K).nrows())
               for j in range((E * K).ncols()))
    return len(mons), K.ncols(), nonzero_smith(K)


def main():
    check_parametric_bezout()
    source_rank, kernel_rank, invariants = check_split_principal_parts()
    print("PASS: exact V_g Bezout/Groebner certificate has N_q=1")
    print(f"PASS: split raw-jet source rank {source_rank}, saturated kernel rank {kernel_rank}")
    print(f"PASS: kernel embedding Smith invariants {invariants}")
    print("PASS: p=2 corrected excess-jet matrix is integrally divisible on K_{2,3}")


if __name__ == "__main__":
    main()
