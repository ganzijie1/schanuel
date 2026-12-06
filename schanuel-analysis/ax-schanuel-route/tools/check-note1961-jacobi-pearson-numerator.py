#!/usr/bin/env python3
"""Checks for Note 1961: exact identities and the N<=4 alpha scan."""

import mpmath as mp
import sympy as sp


def exact_data(scale, maximum):
    L, M, s = 59 * scale, 59 * scale - 1, 7 * scale
    rho = [sp.Integer(1)]
    for k in range(M):
        rho.append(rho[-1] * sp.Rational(
            2 * L - k, (L + s - k) * (2 * L - k - 1)))
    mu = [sum((-1) ** k * rho[k] * (M - k) ** d
              for k in range(M + 1)) for d in range(maximum + 1)]
    return L, M, s, rho, mu


def det_hankel(mu, u, n):
    if n == 0:
        return sp.Integer(1)
    return sp.Matrix(n, n, lambda i, j: mu[u + i + j]).det(
        method="domain-ge")


def det_bordered(mu, u, n):
    if n == 0:
        return sp.Integer(0)
    columns = list(range(n - 1)) + [n]
    return sp.Matrix(n, n, lambda i, j: mu[u + i + columns[j]]).det(
        method="domain-ge")


def monic(mu, u, n, x):
    if n == 0:
        return sp.Poly(1, x)
    gram = sp.Matrix(n, n, lambda i, j: mu[u + i + j])
    rhs = sp.Matrix([-mu[u + n + i] for i in range(n)])
    c = gram.inv() * rhs
    return sp.Poly(x ** n + sum(c[j] * x ** j for j in range(n)), x)


def check_exact_forms_and_obstruction():
    x = sp.symbols("x")
    L, M, s, rho, mu = exact_data(1, 24)
    for u in range(3):
        polys = [monic(mu, u, n, x) for n in range(5)]
        for n in range(4):
            Dn, Dp = det_hankel(mu, u, n), det_hankel(mu, u, n + 1)
            An, Ap = det_bordered(mu, u, n), det_bordered(mu, u, n + 1)
            alpha = Ap / Dp - An / Dn
            coeff_alpha = ((polys[n].nth(n - 1) if n else 0)
                           - polys[n + 1].nth(n))
            h = sum((-1) ** k * rho[k] * (M - k) ** u
                    * polys[n].eval(M - k) ** 2 for k in range(M + 1))
            xh = sum((-1) ** k * rho[k] * (M - k) ** (u + 1)
                     * polys[n].eval(M - k) ** 2 for k in range(M + 1))
            assert sp.factor(alpha - coeff_alpha) == 0
            assert sp.factor(h - Dp / Dn) == 0
            assert sp.factor(xh - alpha * h) == 0

    # Pearson--Ward identity for several polynomial test functions.
    nu = [(-1) ** (M - y) * rho[M - y] for y in range(M + 1)]
    for degree in range(6):
        F = lambda y: sp.Integer(y + 2) ** degree
        lhs = sum(nu[y] * (y + L + 1) * F(y) for y in range(M + 1))
        lhs += sum(nu[y] * (y + s + 2) * (y + L + 1) * F(y + 1)
                   for y in range(M))
        assert sp.factor(lhs - nu[0] * (L + 1) * F(0)) == 0

    # The minimal direct nodewise numerator has both signs.
    p1 = monic(mu, 0, 1, x)
    terms = [(-1) ** k * rho[k] * ((M - k) - (M - 1))
             * p1.eval(M - k) ** 2 for k in range(M + 1)]
    assert len([t for t in terms if bool(t > 0)]) == 29
    assert len([t for t in terms if bool(t < 0)]) == 29


def normalized_moments(scale, maximum):
    L, M, s = 59 * scale, 59 * scale - 1, 7 * scale
    rho = [mp.mpf(1)]
    for k in range(M):
        rho.append(rho[-1] * mp.mpf(2 * L - k)
                   / ((L + s - k) * (2 * L - k - 1)))
    return M, [mp.fsum([(-1) ** k * rho[k]
                        * (mp.mpf(M - k) / M) ** d
                        for k in range(M + 1)])
               for d in range(maximum + 1)]


def alpha_from_coefficients(moment, u, n):
    def subleading(degree):
        if degree == 0:
            return mp.mpf(0)
        gram = mp.matrix(degree)
        rhs = mp.matrix(degree, 1)
        for i in range(degree):
            rhs[i] = -moment[u + degree + i]
            for j in range(degree):
                gram[i, j] = moment[u + i + j]
        return mp.lu_solve(gram, rhs)[degree - 1]
    return subleading(n) - subleading(n + 1)


def check_full_alpha_scan():
    mp.mp.dps = 120
    for scale in range(1, 5):
        M, moment = normalized_moments(scale, 18 * scale)
        minimum_gap = mp.inf
        for u in range(10 * scale - 1):
            order = min(4 * scale, (10 * scale - u) // 2)
            for n in range(order):
                alpha_x = M * alpha_from_coefficients(moment, u, n)
                gap = alpha_x - (M - n)
                assert gap > mp.mpf("1e-30")
                minimum_gap = min(minimum_gap, gap)
        print("N=%d minimum alpha-(M-n): %s" %
              (scale, mp.nstr(minimum_gap, 12)))


if __name__ == "__main__":
    check_exact_forms_and_obstruction()
    check_full_alpha_scan()
    print("Note 1961 Jacobi/Pearson checks: PASS")
