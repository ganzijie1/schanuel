#!/usr/bin/env python3
"""Exact audits for Note 1881, including the minimal D=2 counterexample."""

from math import comb
import sympy as sp


def stirling1(n, j):
    table = [[0] * (j+2) for _ in range(n+1)]
    table[0][0] = 1
    for m in range(1, n+1):
        for k in range(1, min(m, j+1)+1):
            table[m][k] = table[m-1][k-1] + (m-1)*table[m-1][k]
    return table[n][j] if j <= n else 0


def derivative_data(N):
    a = [0] * N
    for n in range(N-1):
        a[n+1] = (-1)**n + 2*sum(
            comb(n, k)*(-1)**(n-k)*a[k] for k in range(n+1))
    b2 = [sum(comb(n, k)*a[k]*a[n-k]
              for k in range(n+1)) // 2 for n in range(N)]
    return a, b2


def actual_tail(D):
    a, b2 = derivative_data(3*D)
    F = sp.Matrix(2*D, D, lambda r, j:
                  comb(D+r, j)*a[D+r-j])
    G = sp.Matrix(2*D, D, lambda r, j:
                  comb(D+r, j)*b2[D+r-j])
    A, B, C, E = F[:D, :], G[:D, :], F[D:, :], G[D:, :]
    return A, E-C*A.inv()*B


def g_layer_matrices(D):
    def alpha(r):
        return 2**(r-1)

    def beta(r):
        return 0 if r < 2 else 2**(r-2)*(2**(r-1)-1)

    F = sp.Matrix(2*D, D, lambda rr, j: sum(
        comb(D+rr, r)*alpha(r)*stirling1(D+rr-r, j)
        for r in range(1, D+rr-j+1)))
    G = sp.Matrix(2*D, D, lambda rr, j: sum(
        comb(D+rr, r)*beta(r)*stirling1(D+rr-r, j)
        for r in range(2, D+rr-j+1)))
    return F, G


def main():
    # Audit exact Stirling convolution against direct g-series expansion.
    g = sp.symbols('g')
    for D in range(1, 5):
        F, G = g_layer_matrices(D)
        V = -sp.log(1-g)
        f = (sp.exp(2*g)-1)/2
        for j in range(D):
            sf = sp.series(f*V**j/sp.factorial(j), g, 0, 3*D).removeO().expand()
            sg = sp.series(f**2*V**j/(2*sp.factorial(j)), g, 0, 3*D).removeO().expand()
            for rr in range(2*D):
                n = D+rr
                direct_f = sf.coeff(g, n)*sp.factorial(n)
                direct_g = sg.coeff(g, n)*sp.factorial(n)
                assert F[rr, j] == direct_f
                assert G[rr, j] == direct_g

    # The complete coordinate matrix is integral lower unitriangular.
    for N in range(1, 14):
        V = sp.symbols('V')
        gv = 1-sp.exp(-V)
        J = sp.Matrix(N, N, lambda n, m:
                      sp.diff(gv**m/sp.factorial(m), V, n).subs(V, 0))
        assert J.det() == 1
        assert all(x == int(x) for x in J)

    # Minimal counterexample and corrected weighted elimination.
    A, T = actual_tail(2)
    C = sp.diag(2, 1)
    Z = T*C.inv()
    H = sp.Matrix([[1, 0], [6, 3]])
    assert H.applyfunc(lambda x: int(x) % 2) == sp.eye(2)
    assert Z == sp.Rational(1, 5)*sp.Matrix([[1, 54], [-22, 62]])
    assert Z.applyfunc(lambda x: (int(sp.numer(x)) % 2) *
                       pow(int(sp.denom(x)), -1, 2) % 2) == sp.Matrix([[1, 0], [0, 0]])
    L_inv = sp.Matrix([[1, 0], [22, 1]])
    assert L_inv*Z == sp.Matrix([[sp.Rational(1, 5), sp.Rational(54, 5)],
                                 [0, 250]])
    assert int(A.det()) % 2 == 1

    print("PASS: Note 1881 exact Stirling window and D=2 counterexample")


if __name__ == "__main__":
    main()
