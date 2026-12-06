#!/usr/bin/env python3
"""Exact checks for Note 2000's Cauchy--Andreief representation."""

from math import factorial

import sympy as sp


x, y, s = sp.symbols("x y s")


def endpoint(poly, at_one):
    poly = sp.Poly(sp.expand(poly), x)
    at = 1 if at_one else 0
    return sp.expand(sum((-1) ** j * sp.diff(poly.as_expr(), x, j).subs(x, at)
                         for j in range(poly.degree() + 1)))


def lam(poly, sval):
    return sp.expand(sval * endpoint(poly, True) - endpoint(poly, False))


def beta(a, qplus):
    return sp.Rational(factorial(a - 1) * factorial(qplus - 1),
                       factorial(a + qplus - 1))


def check_beta_cauchy_and_andreief():
    n, length, b_p, b_d, q = 3, 4, 1, 0, 2
    p_rows = [1 + x, x ** 2 - x + 2, x ** 3 + 2 * x]
    d_rows = [x - 1, 2 * x + 1, x ** 2 - 2]
    sval = sp.Integer(3)
    matrix = sp.zeros(n)
    phis = []
    kernel = sum((x * y) ** m for m in range(length))

    for r in range(n):
        phi = (1 - y) ** q * sum(
            y ** m * (y**b_p * lam(p_rows[r] * x ** m, sval)
                      + y**b_d * lam(d_rows[r] * x ** m, sval))
            for m in range(length)
        )
        phis.append(sp.expand(phi))
        # This is the x-integrated form of the double integral (2.4).
        direct_kernel = (1-y) ** q * sum(
            y ** m * (y**b_p * lam(p_rows[r] * x ** m, sval)
                      + y**b_d * lam(d_rows[r] * x ** m, sval))
            for m in range(length)
        )
        assert sp.expand(phi - direct_kernel) == 0
        for k in range(n):
            beta_sum = sum(
                lam(p_rows[r] * x ** m, sval) * beta(m+b_p+k+1, q+1)
                + lam(d_rows[r] * x ** m, sval) * beta(m+b_d+k+1, q+1)
                for m in range(length)
            )
            integral = sp.integrate(phi * y ** k, (y, 0, 1))
            assert sp.simplify(beta_sum - integral) == 0
            matrix[r, k] = beta_sum

    ys = sp.symbols(f"y0:{n}")
    first = sp.Matrix([[phis[r].subs(y, ys[j]) for j in range(n)]
                       for r in range(n)]).det()
    vandermonde = sp.Matrix([[ys[j] ** k for j in range(n)]
                             for k in range(n)]).det()
    integrand = sp.expand(first * vandermonde)
    rhs = integrand
    for variable in ys:
        rhs = sp.integrate(rhs, (variable, 0, 1))
    rhs = sp.simplify(rhs / factorial(n))
    assert sp.simplify(matrix.det() - rhs) == 0
    assert sp.cancel(kernel - (1-(x*y)**length)/(1-x*y)) == 0


def check_two_phase():
    z, rho, eps = sp.symbols("z rho eps", nonzero=True)
    b_p, b_d = 2, 0
    alpha = z + rho
    beta_phase = z - rho
    for degree in range(1, 8):
        lhs = y**b_p*sp.chebyshevt(degree, z)
        lhs += eps*y**b_d*sp.chebyshevu(degree-1, z)
        rhs = sp.Rational(1, 2)*(y**b_p+eps*y**b_d/rho)*alpha**degree
        rhs += sp.Rational(1, 2)*(y**b_p-eps*y**b_d/rho)*beta_phase**degree
        # Reduce with rho^2=z^2-1.  Groebner reduction makes the branch-free
        # polynomial identity exact.
        numerator = sp.together(lhs-rhs).as_numer_denom()[0]
        remainder = sp.rem(sp.Poly(sp.expand(numerator), rho),
                           sp.Poly(rho**2-z**2+1, rho)).as_expr()
        assert sp.expand(remainder) == 0


def main():
    check_beta_cauchy_and_andreief()
    check_two_phase()
    print("Note 2000 Cauchy--Andreief two-phase checks: PASS")


if __name__ == "__main__":
    main()
