#!/usr/bin/env python3
"""Symbolic checks for the exact one-jump mixed kernel of Note 2075."""

import sympy as sp

x, y = sp.symbols("x y")
z = x*y


def K(length):
    return sum(z**m for m in range(length))


for L in range(3, 10):
    for M in range(0, L+1):
        eta = [1 if m < M else -1 for m in range(L)]
        signed = sum(eta[m]*z**m for m in range(L))
        closed = K(M)-z**M*K(L-M)
        assert sp.expand(signed-closed) == 0
        assert sp.expand((1-z)*signed-(1-2*z**M+z**L)) == 0

        P, D = sp.symbols("P D")
        original = P*K(L)+y*D*signed
        reindexed = (P
                     + y*sum(z**(j-1)*(x*P+eta[j-1]*D)
                             for j in range(1, L))
                     + y*eta[L-1]*D*z**(L-1))
        assert sp.expand(original-reindexed) == 0

# Chebyshev identities and the explicit right/left formulas.
u = sp.symbols("u")
for d in range(1, 9):
    Td = sp.chebyshevt(d, u)
    Ud1 = sp.chebyshevu(d-1, u)
    Ud = sp.chebyshevu(d, u)
    Udm2 = 0 if d == 1 else sp.chebyshevu(d-2, u)
    assert sp.expand(Td+u*Ud1-Ud) == 0
    assert sp.expand(Td-u*Ud1+Udm2) == 0

    for L in range(4, 9):
        for M in range(1, L):
            E = sp.symbols("E")
            P = E*Td
            Dright = E*Ud1
            signed = K(M)-z**M*K(L-M)
            original_right = P*K(L)+y*Dright*signed
            rhs_right = (P + y*x*E*(K(M)*Ud
                         - z**M*K(L-M-1)*Udm2)
                         - y*Dright*z**(L-1))
            check_right = sp.together((original_right-rhs_right).subs(u, 1/x))
            assert sp.simplify(check_right) == 0

            Dleft = -E*Ud1
            original_left = P*K(L)+y*Dleft*signed
            rhs_left = (P + y*x*E*(-K(M)*Udm2
                        + z**M*K(L-M-1)*Ud)
                        + y*E*Ud1*z**(L-1))
            check_left = sp.together((original_left-rhs_left).subs(u, 1/x))
            assert sp.simplify(check_left) == 0

print("Note 2075 checks passed: signed geometric kernel, exact endpoint "
      "reindexing, and both Chebyshev-flag formulas.")
