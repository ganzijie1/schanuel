#!/usr/bin/env python3
"""Symbolic audits for Note 1877; the all-order packet lemma stays open."""

from math import comb, factorial

import sympy as sp


x, z = sp.symbols("x z")


def stirling1_table(nmax):
    table = [[0] * (nmax + 1) for _ in range(nmax + 1)]
    table[0][0] = 1
    for n in range(1, nmax + 1):
        for j in range(1, n + 1):
            table[n][j] = table[n - 1][j - 1] + (n - 1) * table[n - 1][j]
    return table


def basis_column(size, r, j, stirling):
    # Jets of g^[r] V(g)^j/j!.
    return sp.Matrix([
        0 if n < r else comb(n, r) * stirling[n - r][j]
        for n in range(size)
    ])


def mixed_matrix(D, k, parameter):
    size = 2 * D + k
    stirling = stirling1_table(size)
    basis = {(r, j): basis_column(size, r, j, stirling)
             for r in range(size) for j in range(D)}
    zero = sp.zeros(size, 1)
    cols = [basis[0, j] for j in range(D)]
    cols += [sum((parameter**e * basis[e + 1, j]
                  for e in range(size - 1)), zero)
             for j in range(D)]
    cols += [sum(((2**(e + 1) - 1) * parameter**e * basis[e + 2, j]
                  for e in range(size - 2)), zero)
             for j in range(k)]
    return sp.Matrix.hstack(*cols)


def node_column(size, lam, j, stirling):
    # Jets of exp(lam*g) V(g)^j/j!.
    return sp.Matrix([
        sum(comb(n, r) * lam**r * stirling[n - r][j]
            for r in range(n + 1))
        for n in range(size)
    ])


def v2(n):
    n = abs(int(n))
    if not n:
        return 10**9
    ans = 0
    while n % 2 == 0:
        ans += 1
        n //= 2
    return ans


def audit_reduced_alternant():
    D, k, size = 2, 1, 5
    l0, l1, l2 = sp.symbols("l0 l1 l2")
    stirling = stirling1_table(size)
    cols = []
    for lam, multiplicity in ((l0, D), (l1, D), (l2, k)):
        cols += [node_column(size, lam, j, stirling)
                 for j in range(multiplicity)]
    W = sp.Matrix.hstack(*cols).det(method="domain-ge")
    collision = (l1 - l0)**D * (l2 - l0)**k * (l2 - l1)**k
    tau = sp.cancel(W / collision)
    assert sp.Poly(tau, l0, l1, l2).domain == sp.ZZ
    assert sp.expand(tau.subs({l0: 0, l1: x, l2: 2*x})
                     - mixed_matrix(D, k, x).det()) == 0


def schur_factorization(K, D):
    H = K[:D, :D]
    top = K[:D, D:]
    bottom0 = K[D:, :D]
    bottom = K[D:, D:]
    residual = bottom - bottom0 * H.inv() * top
    A = residual[:D, :D]
    B = residual[:D, D:]
    C = residual[D:, :D]
    E = residual[D:, D:]
    T = E - C * A.inv() * B
    return H, A, T


def audit_structure_and_filtration():
    # This range is deliberately small: it checks the symbolic identities,
    # rather than presenting a larger finite scan as evidence for the lemma.
    for D in range(1, 5):
        for k in range(1, D + 1):
            K = mixed_matrix(D, k, 2*z)
            det = sp.Poly(sp.expand(K.det(method="domain-ge")), z)
            a = k * (D - 1)
            assert det.nth(0) == 2**a
            for (degree,), coefficient in det.terms():
                if degree:
                    assert v2(coefficient) >= a + 1

            # Stronger factorial/Hurwitz packet target: finite consistency
            # evidence only, but it explains the binary-digit surplus.
            raw = sp.Poly(sp.expand(mixed_matrix(D, k, x).det(
                method="domain-ge")), x)
            for (degree,), coefficient in raw.terms():
                assert sp.Rational(coefficient * factorial(degree),
                                   2**a).q == 1

            if D <= 3:
                H, A, T = schur_factorization(K, D)
                assert H.det() == 1
                assert sp.cancel(K.det() - A.det() * T.det()) == 0
                assert int(A.det().subs(z, 0)) % 2 == 1
                assert all(int(c) % 2 == 0
                           for (degree,), c in sp.Poly(A.det(), z).terms()
                           if degree)


def audit_minimal_failures():
    p21 = sp.expand(mixed_matrix(2, 1, x).det())
    assert p21 == 2*x**4 - 3*x**3 + x**2 - 6*x + 2
    assert any(sp.Rational(c, 2).q != 1
               for c in sp.Poly(p21, x).all_coeffs())
    assert sp.expand(p21.subs(x, 2*z) / 2) == (
        16*z**4 - 12*z**3 + 2*z**2 - 6*z + 1)

    for D, k in ((1, 1), (2, 1), (2, 2)):
        K = mixed_matrix(D, k, 2*z)
        comparison = K.subs(z, 0).inv() * K
        assert all(sp.Poly(q, z).domain == sp.ZZ for q in comparison)

    K = mixed_matrix(3, 1, 2*z)
    comparison = K.subs(z, 0).inv() * K
    bad = sp.expand(comparison[1, 5])
    assert bad == -450*z**3 + 660*z**2 - sp.Rational(135, 2)*z
    assert sp.Poly(bad, z).domain == sp.QQ

    # The factorial-scaled bound is a packet statement, not a termwise one.
    D, k, size = 3, 1, 7
    stirling = stirling1_table(size)
    e1, e2 = (0, 0, 1), (1,)
    cols = [basis_column(size, 0, j, stirling) for j in range(D)]
    cols += [factorial(e) * basis_column(size, e + 1, j, stirling)
             for j, e in enumerate(e1)]
    cols += [factorial(e) * (2**(e + 1) - 1)
             * basis_column(size, e + 2, j, stirling)
             for j, e in enumerate(e2)]
    assert sp.Matrix.hstack(*cols).det() == 342
    assert v2(342) == 1 < k * (D - 1)

    # Nor can every positive Hurwitz packet be even.
    p21 = sp.Poly(p21, x)
    assert p21.nth(1) * factorial(1) // 2 == -3


def audit_first_hurwitz_packet():
    # Formula (5.4), obtained from the confluent inverse/Jacobi trace.
    t = sp.symbols("t")
    for D in range(1, 8):
        generating = sp.series(
            t * (3 - 3**D * (1 - sp.Rational(2, 3) * t) ** D)
            / (2 * (1 - t) ** 2),
            t,
            0,
            D + 1,
        ).removeO().expand()
        for k in range(1, D + 1):
            K = mixed_matrix(D, k, x)
            p1 = sp.diff(K.det(method="domain-ge"), x).subs(x, 0)
            value = sp.cancel(p1 / 2 ** (k * (D - 1)))
            closed = sp.Rational(3 * k, 2) - sp.Rational(3**D, 2) * sum(
                (k - a) * comb(D, a) * (-sp.Rational(2, 3)) ** a
                for a in range(k)
            )
            assert value == closed == generating.coeff(t, k)
            assert value.q == 1


def main():
    audit_reduced_alternant()
    audit_structure_and_filtration()
    audit_minimal_failures()
    audit_first_hurwitz_packet()
    print("PASS: Note 1877 mixed tau, Fitting filtration, and obstructions")


if __name__ == "__main__":
    main()
