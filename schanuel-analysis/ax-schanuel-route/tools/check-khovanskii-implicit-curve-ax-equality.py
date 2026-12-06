#!/usr/bin/env python3
"""Finite algebra audit for Note 1801 (not a proof of Ax--Schanuel)."""

import sympy as sp


def main() -> None:
    X1, X2, Y1, Y2 = sp.symbols("X1 X2 Y1 Y2")
    c1, v = sp.symbols("c1 v")
    P1 = Y1 - 1
    P2 = X2 - X1**2 + Y2 + Y1
    polynomials = (P1, P2)
    xs = (X1, X2)
    ys = (Y1, Y2)

    jac = sp.Matrix(
        [
            [sp.diff(p, xs[j]) + ys[j] * sp.diff(p, ys[j]) for j in range(2)]
            for p in polynomials
        ]
    )
    jac_at_center = sp.simplify(jac.subs({X1: 0, Y1: 1, Y2: v}))
    assert jac_at_center == sp.Matrix([[1, 0], [1, v + 1]])
    assert sp.factor(jac_at_center.det()) == v + 1

    # The centre equation is c2 + v + 1 = 0 with v=exp(c2)>0.
    c2 = sp.symbols("c2")
    assert sp.expand(P2.subs({X1: 0, X2: c2, Y1: 1, Y2: v})) == c2 + v + 1

    # The implicit equations really reduce to the claimed hypersurface relation.
    t, z1, z2, ez2 = sp.symbols("t z1 z2 ez2")
    restricted_p2 = P2.subs({X1: z1, X2: z2, Y1: 1 + t, Y2: ez2})
    assert sp.expand(restricted_p2) == -z1**2 + z2 + ez2 + t + 1

    # Wronskian certificate for A not in {0,1}.
    u, A = sp.symbols("u A")
    funcs = [sp.Integer(1), u, u**2, sp.exp(u), sp.exp(A * u)]
    wronskian = sp.det(sp.Matrix([[sp.diff(f, u, k) for f in funcs] for k in range(5)]))
    expected = 2 * A**3 * (A - 1) * sp.exp((A + 1) * u)
    assert sp.simplify(wronskian - expected) == 0

    # Coefficient comparison for the stabilizer of P2.
    a1, a2, b1, b2, lam = sp.symbols("a1 a2 b1 b2 lam")
    moved_minus_scaled = sp.expand(
        (X2 + a2) - (X1 + a1) ** 2 + b2 * Y2 + b1 * Y1 - lam * P2
    )
    poly = sp.Poly(moved_minus_scaled, X1, X2, Y1, Y2)
    solution = sp.solve(poly.coeffs(), [lam, a1, a2, b1, b2], dict=True)
    assert solution == [{a1: 0, a2: 0, b1: 1, b2: 1, lam: 1}]

    # P2 is primitive and degree one in X2, the elementary irreducibility proxy used.
    assert sp.Poly(P2, X2).degree() == 1
    assert sp.Poly(P2, X2).LC() == 1

    # Dimension ledger once rho=n=2 is independently established.
    n = rho = 2
    lower = rho + 1
    upper = n + 1
    assert lower == upper == 3

    print("Note 1801 finite algebra audit: PASS")
    print("Jacobian determinant:", jac_at_center.det())
    print("Wronskian:", sp.factor(wronskian))
    print("Stabilizer solution:", solution[0])
    print("Ax ledger (the theorem itself is an external input):", lower, "<= tau <=", upper)


if __name__ == "__main__":
    main()
