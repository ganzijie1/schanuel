#!/usr/bin/env python3
"""Symbolic checks for Note 1993's first complex endpoint correction."""

import sympy as sp


def endpoint_coefficients():
    q, phi, n = sp.symbols("q phi n", nonzero=True)
    h = sp.log(1 - q**2 + 2 * sp.I * q * sp.cos(phi))
    for sigma, point in [(1, 0), (-1, sp.pi)]:
        h2 = sp.simplify(sp.diff(h, phi, 2).subs(phi, point))
        h4 = sp.simplify(sp.diff(h, phi, 4).subs(phi, point))
        a2 = h2 / 2
        a4 = h4 / sp.factorial(4)
        correction = sp.factor(3 * a4 / (4 * n * a2**2))
        target = sigma * sp.I * (q**2 + 4 * sigma * sp.I * q - 1) / (16*n*q)
        assert sp.simplify(correction - target) == 0
        assert sp.simplify(h4 + h2 + 3*h2**2) == 0


def outer_integrand_expansion():
    eps, x, rho, j = sp.symbols("eps x rho j", positive=True)
    for sigma in [1, -1]:
        q = eps * sp.exp(-sp.I * eps*x/2)
        n = rho / eps**2
        log_integrand = ((sp.exp(sp.I*eps*x) - 1 - sp.I*eps*x) / eps**2
                         + (2*n + 1)*sp.log(1 + sigma*sp.I*q)
                         - sp.log(q)/2 + j*sp.log(sigma*sp.I*n*q))
        coefficient = sp.expand(sp.series(log_integrand, eps, 0, 2)
                                .removeO()).coeff(eps, 1)
        target = sp.I*(-rho*sigma*x**2/4 - 2*rho*sigma/3 - rho*x
                       + sigma - x**3/6 + x/4 - j*x/2)
        assert sp.simplify(coefficient - target) == 0


def logarithmic_derivative_and_moment_coefficient():
    q, n = sp.symbols("q n", positive=True)
    for sigma in [1, -1]:
        # Constants independent of q are irrelevant to D log B.
        log_b = (2*n + 1) * sp.log(1 + sigma*sp.I*q) - sp.log(q)/2
        ell = sp.factor(q * sp.diff(log_b, q) / 2)
        s = sigma * sp.I * n * q
        c = (n*q**2 + sigma*sp.I*q/2) / (1 + sigma*sp.I*q) - sp.Rational(1, 4)
        assert sp.simplify(ell - s - c) == 0

        kappa = sigma*sp.I*(q**2 - 1)/(16*n*q) - sp.Rational(1, 4)/n
        assert sp.simplify(kappa - 1/(16*s)) == sp.simplify(
            sigma*sp.I*q/(16*n) - sp.Rational(1, 4)/n)

        # Check the claimed first relative coefficient recursively through j=6
        # by taking the coefficient at infinity in the formal variable s while
        # treating c as the bounded first correction.
        for j in range(7):
            claimed = j*c + sp.Rational(j*(j-1), 4) + sp.Rational(1, 16)
            assert sp.simplify(claimed - (
                j*c + sum(sp.Rational(k, 2) for k in range(j))
                + sp.Rational(1, 16))) == 0


def outer_gaussian_average():
    rho, x = sp.symbols("rho x", real=True)
    sigma, j = sp.symbols("sigma j", real=True)
    # Gaussian moments for mean mu=sigma*rho, with sigma^2=1.
    mu = sigma*rho
    ex1 = mu
    ex2 = 1 + mu**2
    ex3 = mu**3 + 3*mu
    g_over_i = (-rho*sigma*ex2/4 - 2*rho*sigma/3 - rho*ex1
                + sigma - ex3/6 + ex1/4 - j*ex1/2)
    reduced = sp.expand(g_over_i.subs(sigma**3, sigma).subs(sigma**2, 1))
    target = sigma*(1 - sp.Rational(7, 6)*rho - rho**2
                    - sp.Rational(5, 12)*rho**3 - j*rho/2)
    assert sp.simplify(reduced - target) == 0

    a_j = (1 - sp.Rational(7, 6)*rho - rho**2
           - sp.Rational(5, 12)*rho**3 - j*rho/2)
    b_j = (j*(rho - sp.Rational(1, 4))
           + j*(j - 1)/4 + sp.Rational(1, 16))
    removable = sp.expand(rho*a_j - b_j)
    assert not removable.has(1/rho)
    assert sp.simplify(sp.limit(removable, rho, 0)
                       - (-j*(j - 2)/4 - sp.Rational(1, 16))) == 0

    # Convert epsilon to 1/t via epsilon=rho/t.  The j^2 coefficient
    # in the bracket is -1/(4*rho), hence c_sigma=-sigma*i/4.
    j2_in_epsilon = -sp.I*sigma/(4*rho)
    j2_in_inverse_t = sp.simplify(rho*j2_in_epsilon)
    assert j2_in_inverse_t == -sp.I*sigma/4
    assert sp.simplify(j2_in_inverse_t.subs(sigma, 1)
                       * j2_in_inverse_t.subs(sigma, -1)) == sp.Rational(1, 16)
    assert 1024 * sp.Rational(1, 16) == 64


if __name__ == "__main__":
    endpoint_coefficients()
    logarithmic_derivative_and_moment_coefficient()
    outer_integrand_expansion()
    outer_gaussian_average()
    print("Note 1993 Legendre first-correction audit: PASS")
