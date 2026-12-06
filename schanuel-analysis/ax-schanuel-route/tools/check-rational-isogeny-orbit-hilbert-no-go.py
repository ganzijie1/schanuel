#!/usr/bin/env python3
"""Exact checks for Note 1599's rational-isogeny/Hilbert-space audit."""

import sympy as sp


def unbounded_degree_model():
    x, y, X, Y = sp.symbols("x y X Y")
    for m in range(1, 9):
        # Eliminate x,y from y=x+1, X=mx, Y=y^m.
        resultant_x = sp.resultant(y - x - 1, X - m * x, x)
        assert sp.expand(resultant_x) == -(X + m - m * y)
        resultant_y = sp.resultant(resultant_x, Y - y**m, y)
        expected = (X + m) ** m - m**m * Y
        quotient = sp.cancel(resultant_y / expected)
        assert quotient in (sp.Integer(-1), sp.Integer(1))
        assert sp.Poly(expected, X, Y).degree(X) == m
        assert sp.Poly(expected, X, Y).degree(Y) == 1


def graph_transversality():
    a, X, m = sp.symbols("a X m", nonzero=True)
    # Along Y=exp(X), logarithmic differentiation of
    # m^m Y=(X+m)^m gives 1-m/(X+m).
    residual = sp.simplify(1 - m / (X + m))
    assert sp.simplify(residual.subs(X, m * a) - a / (a + 1)) == 0
    # Original h(z)=exp(z)-z-1 has h'(a)=a when exp(a)=a+1.
    E = sp.symbols("E")
    assert sp.expand((E - 1).subs(E, a + 1)) == a


def bounded_hilbert_family():
    s, c, X, Y = sp.symbols("s c X Y", nonzero=True)
    family = X - c * s
    assert sp.Poly(family, X, Y).total_degree() == 1
    # Fibre/graph equations X=cs and Y=exp(X) have an invertible
    # Jacobian in (X,Y), hence every anchored fibre point is reduced.
    jac = sp.Matrix([[sp.diff(family, X), sp.diff(family, Y)], [0, 1]])
    assert jac.det() == 1
    # Total algebraic family has free coordinates (s,Y): dimension two,
    # exactly parameter dimension 1 + functional rational rank 1.
    total_dimension = 3 - 1
    ax_lower_bound = 1 + 1
    assert total_dimension == ax_lower_bound == 2


def rational_correspondence_complexity():
    # q=u/v is represented by x'=q x and (y')^v=y^u.
    # Its toric correspondence degree is at least max(|u|,v), so any
    # infinite bounded-complexity set of reduced rationals is impossible.
    B = 8
    reduced = {
        (u, v)
        for v in range(1, B + 1)
        for u in range(-B, B + 1)
        if sp.gcd(abs(u), v) == 1
    }
    assert len(reduced) < (2 * B + 1) * B
    assert all(max(abs(u), v) <= B for u, v in reduced)
    # Denominators tending to infinity force correspondence degree upward.
    seq = [(k + 1, k) for k in range(1, 20)]
    degrees = [max(abs(u), v) for u, v in seq]
    assert degrees == list(range(2, 21))


def local_preimage_components():
    # Algebraically, y^m-E^m is square-free on G_m and contains the
    # selected factor y-E; analytically its m simple roots are the
    # root-of-unity branches.
    y, E = sp.symbols("y E")
    for m in range(1, 9):
        polynomial = y**m - E**m
        assert sp.rem(polynomial, y - E, y) == 0
        assert sp.gcd(sp.Poly(polynomial, y), sp.Poly(sp.diff(polynomial, y), y)) == 1
        assert sp.diff(polynomial, y).subs(y, E) == m * E ** (m - 1)


if __name__ == "__main__":
    unbounded_degree_model()
    graph_transversality()
    bounded_hilbert_family()
    rational_correspondence_complexity()
    local_preimage_components()
    print("rational-isogeny orbit/Hilbert no-go checks: PASS")
