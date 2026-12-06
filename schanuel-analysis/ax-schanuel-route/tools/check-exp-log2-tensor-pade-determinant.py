#!/usr/bin/env python3
"""Exact finite audit for the decomposable e/log(2) Pade tensor packet."""

import math

import sympy as sp


Z = sp.symbols("Z")


def e_pair(n: int):
    Q = sum(
        (-1) ** k * sp.binomial(2 * n - k, n) * Z**k / sp.factorial(k)
        for k in range(n + 1)
    )
    P = sp.expand(Q.subs(Z, -Z))
    q = sp.expand(sp.factorial(n) * Q.subs(Z, 1))
    p = sp.expand(sp.factorial(n) * P.subs(Z, 1))
    assert q.is_Integer and p.is_Integer
    return sp.expand(P), sp.expand(Q), sp.Integer(p), sp.Integer(q)


def log_pair(n: int):
    # x^n B(1/x)=P_n(1-2x), written directly in reversed coefficients.
    B = sum(
        (-1) ** k * sp.binomial(n, k) * sp.binomial(n + k, k) * Z ** (n - k)
        for k in range(n + 1)
    )
    log_series = sp.series(sp.log(1 - Z), Z, 0, 2 * n + 2).removeO()
    product = sp.expand(B * log_series)
    A = sp.expand(sum(product.coeff(Z, k) * Z**k for k in range(n + 1)))
    d = sp.ilcm(*range(1, n + 1)) if n >= 2 else 1
    assert all((d * coefficient).is_Integer for coefficient in sp.Poly(A, Z).all_coeffs())
    bval = sp.expand(B.subs(Z, -1))
    aval = sp.expand(A.subs(Z, -1))
    return sp.expand(A), sp.expand(B), sp.Integer(d * aval), sp.Integer(d * bval), d


def main() -> None:
    # Functional Pade orders and exact integral remainders at small levels.
    t = sp.symbols("t", real=True)
    for n in range(1, 7):
        P, Q, p, q = e_pair(n)
        remainder_series = sp.series(Q * sp.exp(Z) - P, Z, 0, 2 * n + 3).removeO()
        assert all(sp.expand(remainder_series).coeff(Z, k) == 0 for k in range(2 * n + 1))
        lead = sp.expand(remainder_series).coeff(Z, 2 * n + 1)
        assert lead == sp.Rational((-1) ** n, sp.factorial(2 * n + 1))

        e_lhs = sp.N(q * sp.E - p, 50)
        e_integral = (-1) ** n / sp.factorial(n) * sp.integrate(
            sp.exp(t) * t**n * (1 - t) ** n, (t, 0, 1)
        )
        assert abs(float(sp.N(e_lhs - e_integral, 30))) < 1e-25

        A, B, r, s, d = log_pair(n)
        log_remainder = sp.series(B * sp.log(1 - Z) - A, Z, 0, 2 * n + 3).removeO()
        assert all(sp.expand(log_remainder).coeff(Z, k) == 0 for k in range(2 * n + 1))
        assert sp.expand(B.subs(Z, -1)) == (-1) ** n * sp.legendre(n, 3)

        # Numerical check of R_n(-1) against the exact integral formula.
        lhs = sp.N(B.subs(Z, -1) * sp.log(2) - A.subs(Z, -1), 50)
        integral = (-1) ** n * sp.integrate(t**n * (1 - t) ** n / (1 + t) ** (n + 1), (t, 0, 1))
        assert abs(float(sp.N(lhs - integral, 30))) < 1e-25

    # Adjacent coefficient matrices and their exact Kronecker determinant.
    m = n = 2
    _, _, pe0, qe0 = e_pair(m)
    _, _, pe1, qe1 = e_pair(m + 1)
    _, _, rl0, sl0, _ = log_pair(n)
    _, _, rl1, sl1, _ = log_pair(n + 1)
    Me = sp.Matrix([[qe0, -pe0], [qe1, -pe1]])
    Ml = sp.Matrix([[sl0, -rl0], [sl1, -rl1]])
    assert Me.det() != 0 and Ml.det() != 0
    tensor = sp.kronecker_product(Me, Ml)
    assert sp.expand(tensor.det() - Me.det() ** 2 * Ml.det() ** 2) == 0

    e, ell = sp.symbols("e ell")
    monomials = sp.Matrix([e * ell, e, ell, 1])
    products = sp.Matrix(
        [
            (qe0 * e - pe0) * (sl0 * ell - rl0),
            (qe0 * e - pe0) * (sl1 * ell - rl1),
            (qe1 * e - pe1) * (sl0 * ell - rl0),
            (qe1 * e - pe1) * (sl1 * ell - rl1),
        ]
    )
    assert all(sp.expand(value) == 0 for value in tensor * monomials - products)

    # Exact 2x2 Cartesian grid Vandermonde factorization.
    u0, u1 = sp.Rational(pe0, qe0), sp.Rational(pe1, qe1)
    v0, v1 = sp.Rational(rl0, sl0), sp.Rational(rl1, sl1)
    grid = [(u0, v0), (u0, v1), (u1, v0), (u1, v1)]
    evaluation = sp.Matrix([[x * y, x, y, 1] for x, y in grid])
    expected_abs = (u1 - u0) ** 2 * (v1 - v0) ** 2
    assert evaluation.det() != 0
    assert sp.simplify(evaluation.det() ** 2 - expected_abs**2) == 0

    lam = 3 + 2 * sp.sqrt(2)
    a_log = sp.N(sp.log(lam) - 1, 15)
    h_log = sp.N(1 + sp.log(lam), 15)

    print("Note 1812 exact tensor Pade audit: PASS")
    print("Me determinant:", Me.det())
    print("Mlog determinant:", Ml.det())
    print("tensor determinant:", tensor.det())
    print("grid determinant:", evaluation.det())
    print("log2 smallness/height rates:", a_log, h_log)
    print("Kronecker nonvanishing is exact but supplies no mixed height surplus.")


if __name__ == "__main__":
    main()
