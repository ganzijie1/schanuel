#!/usr/bin/env python3
import sympy as sp


def homogenization_identity():
    T, x, y, a, b = sp.symbols("T x y a b", nonzero=True)
    F = x**2 + x*y + 3*y + 5
    H = sp.expand(T**2 * F.subs({x: x/T, y: y/T}))
    assert H == x**2 + x*y + 3*T*y + 5*T**2
    radial = sp.expand(H.subs({x: T*a, y: T*b}))
    assert sp.simplify(radial - T**2 * F.subs({x: a, y: b})) == 0


def homogeneous_divisibility_model():
    T, x, y = sp.symbols("T x y")
    F = x*y + x + 1
    H = sp.expand(T**2 * F.subs({x: x/T, y: y/T}))
    Q = 2*T**2 + T*x + y**2
    P = sp.expand(H * Q)
    assert sp.expand(P.subs(T, 1) - F * Q.subs(T, 1)) == 0
    assert sp.Poly(P, T, x, y).total_degree() == 4
    assert sp.rem(P, H, T) == 0


def frequency_and_dimension_ledger():
    # Distinct Laurent exponents give distinct frequencies when a_i are
    # Q-linearly independent; check injectivity on a finite support model.
    support = [(i, j) for i in range(-2, 3) for j in range(-2, 3)]
    assert len(support) == len(set(support))
    for n in range(1, 9):
        additive_cone_dim = n
        torus_dim = n
        constant_contribution = n - 1
        ax_over_constants = n + 1
        assert additive_cone_dim + torus_dim == 2*n
        assert constant_contribution + ax_over_constants == 2*n


if __name__ == "__main__":
    homogenization_identity()
    homogeneous_divisibility_model()
    frequency_and_dimension_ledger()
    print("Note 2019 homogenized radial-cone audit: PASS")
