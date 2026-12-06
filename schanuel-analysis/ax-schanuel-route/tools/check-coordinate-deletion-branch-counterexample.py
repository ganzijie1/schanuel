#!/usr/bin/env python3
"""Verify the minimal finite-deletion/branch counterexample of Note 1578."""

import sympy as sp


def main():
    t, u, v, T, S = sp.symbols("t u v T S")

    x1, y1 = t**2, t**2 + 1
    x2, y2 = (t - 1)**3, (t - 1)**3 + 1

    # The two deletion fields are Q(t^2) and Q((t-1)^3).
    disc2 = sp.discriminant(T**2 - u, T)
    disc3 = sp.discriminant(S**3 - v, S)
    assert disc2 == 4 * u
    assert disc3 == -27 * v**2
    pullback2 = sp.expand(disc2.subs(u, x1))
    pullback3 = sp.expand(disc3.subs(v, x2))
    assert pullback2 == 4 * t**2
    assert pullback3 == sp.expand(-27 * (t - 1)**6)
    assert sp.gcd(pullback2, pullback3) == 1

    # No rational affine relation q1*x1+q2*x2=c is identically satisfied.
    q1, q2, c = sp.symbols("q1 q2 c")
    coefficients = sp.Poly(sp.expand(q1 * x1 + q2 * x2 - c), t).all_coeffs()
    solution = sp.solve(coefficients, (q1, q2, c), dict=True)
    assert solution == [{c: 0, q1: 0, q2: 0}]

    # Generic tangency to the exponential distribution is impossible.
    # A tangent lambda*d/dt equals alpha*D1+beta*D2 only if the residuals
    # y_i*x_i' - y_i' vanish.  They do not vanish identically.
    residual1 = sp.expand(y1 * sp.diff(x1, t) - sp.diff(y1, t))
    residual2 = sp.expand(y2 * sp.diff(x2, t) - sp.diff(y2, t))
    assert residual1 == 2 * t**3
    assert residual2 == sp.expand(3 * (t - 1)**5)
    assert sp.gcd(residual1, residual2) == 1

    print("degree-two discriminant pullback:", pullback2)
    print("degree-three discriminant pullback:", pullback3)
    print("branch gcd:", sp.gcd(pullback2, pullback3))
    print("distribution tangency residuals:", residual1, residual2)
    print("PASS: finite deletion projections have disjoint affine branch loci")
    print("PASS: no rational affine additive relation and no generic D-tangency")


if __name__ == "__main__":
    main()
