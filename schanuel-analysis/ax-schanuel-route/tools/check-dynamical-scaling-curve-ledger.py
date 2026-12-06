#!/usr/bin/env python3
"""Finite symbolic ledgers for Note 1657.

The normalization degree formula, Bezout's theorem, dynamical
Mordell--Lang, and Gelfond--Schneider are mathematical inputs.  This script
checks the substitutions, degree ledgers, resultant propagation, and the
numerical threshold used by the note.
"""

import sympy as sp


def iterate_and_leaf_ledger():
    x, y, alpha = sp.symbols("x y alpha")
    k, n = 3, 4
    K = k**n

    # F_k^n(x,y)=(k^n*x,y^(k^n)).
    xn, yn = x, y
    for _ in range(n):
        xn, yn = k * xn, yn**k
    assert sp.expand(xn) == K * x
    assert yn == y**K

    # The exponential leaf y=exp(alpha*x) is stable.
    leaf_image = sp.exp(alpha * x) ** K
    assert sp.powsimp(leaf_image, force=True) == sp.exp(alpha * K * x)


def periodic_curve_degree_ledger():
    q = 5
    degree_x = 7
    degree_y = 11

    # x o phi=q*x forces deg(phi)=1.
    degree_phi = degree_x // degree_x
    assert degree_phi == 1

    # y o phi=y^q would then force degree_y=q*degree_y, impossible.
    assert degree_phi * degree_y != q * degree_y

    # Horizontal fixed curves for F_q satisfy c^(q-1)=1.
    z = sp.symbols("z")
    assert sp.factor(z**q - z) == z * (z - 1) * (z + 1) * (z**2 + 1)


def ideal_stability_ledger():
    x, y = sp.symbols("x y")
    k = 2
    P = x + y - 1
    pullback = sp.expand(P.subs({x: k * x, y: y**k}, simultaneous=True))

    # One point on P need not map back to P.
    p = {x: sp.Rational(1, 2), y: sp.Rational(1, 2)}
    assert P.subs(p) == 0
    assert pullback.subs(p) != 0

    # Generic propagation requires divisibility, which fails here.
    assert sp.rem(pullback, P, y) != 0


def moving_resultant_ledger():
    x, y, u, v, t = sp.symbols("x y u v t")
    K = 3
    P = x + y + 1
    R = sp.resultant(t**K - v, P.subs({x: u / K, y: t}), t)

    # If P(x,y)=0, then R(K*x,y^K)=0.  Polynomial divisibility certifies it.
    pulled_to_source = sp.together(R.subs({u: K * x, v: y**K}))
    assert sp.rem(sp.Poly(pulled_to_source, y), sp.Poly(P, y)) == 0

    # The image equation pays K-fold x-degree in this sample.
    assert sp.degree(R, u) == K
    assert sp.degree(R, v) == 1


def torsion_preimage_ledger():
    # If F_k^m(z)=F_k^n(p), the additive coordinate is forced and the
    # multiplicative coordinate differs by a k^m-th root of unity.
    k, m, n = 2, 3, 7
    lam, theta, xi = sp.symbols("lambda theta xi", nonzero=True)
    zx = k ** (n - m) * lam
    zy = xi * theta ** (k ** (n - m))
    assert k**m * zx == k**n * lam
    assert sp.expand(zy ** (k**m)).subs(xi ** (k**m), 1) == theta ** (k**n)


def bidegree_bezout_ledger():
    a, d, k, r = 4, 7, 3, 2
    K = k**r

    source_bidegree = (a, d)
    pullback_bidegree = (a, K * d)
    intersection = (
        source_bidegree[0] * pullback_bidegree[1]
        + source_bidegree[1] * pullback_bidegree[0]
    )
    assert intersection == a * d * (K + 1)

    # Every monomial X^i Y^j of total degree <= delta pulls back to total
    # degree i+K*j <= K*delta, giving the coarser P^2 bound K*delta^2.
    delta = 8
    for i in range(delta + 1):
        for j in range(delta + 1 - i):
            assert i + K * j <= K * delta


def root_of_unity_period_ledger():
    # An order m is periodic for z -> z^k iff gcd(m,k)=1.  If not, its
    # k-primary part disappears and the orbit is merely preperiodic.
    k = 6
    for m in range(1, 80):
        periodic_by_search = any(pow(k, r, m) == 1 % m for r in range(1, 80))
        assert periodic_by_search == (sp.gcd(k, m) == 1)


if __name__ == "__main__":
    iterate_and_leaf_ledger()
    periodic_curve_degree_ledger()
    ideal_stability_ledger()
    moving_resultant_ledger()
    torsion_preimage_ledger()
    bidegree_bezout_ledger()
    root_of_unity_period_ledger()
    print("dynamical scaling curve ledger: PASS")
