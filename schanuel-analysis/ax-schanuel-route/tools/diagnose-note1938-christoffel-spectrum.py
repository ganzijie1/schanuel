#!/usr/bin/env python3
"""High-precision spectrum of the bordered Christoffel component pencil."""

from math import comb, factorial

import mpmath as mp
import sympy as sp


def laguerre_packet_coefficients(k, h, a):
    """Coefficients of sum_l C(h,l)(-1)^m m! L_m^(a-m)."""
    out = [0] * (k + h + 1)
    for ell in range(h + 1):
        m = k + ell
        for degree in range(m + 1):
            out[degree] += (
                comb(h, ell)
                * (-1) ** (m + degree)
                * factorial(m)
                // factorial(degree)
                * int(sp.binomial(a, m - degree))
            )
    return out


def moment(n):
    assert n >= 0
    return mp.factorial(n) * mp.hyperu(n + 1, n + 1, 1)


def border_scalar(power, q):
    f = lambda y: y**power / (1 + y) * mp.gammainc(1 - q, y, mp.inf)
    return mp.quad(f, [0, 1, 5, 20, 50, 100, mp.inf])


def component(n_scale, c):
    L, s = 59 * n_scale, 7 * n_scale
    q, g, h = L - s, 4 * n_scale, 2 * n_scale
    matrix = mp.matrix(g, g)
    b0 = border_scalar(L + c - 1, q)

    for k in range(g):
        for j in range(1, g):
            coefficients = laguerre_packet_coefficients(k, h, j - q)
            matrix[k, j] = mp.fsum(
                coefficient * moment(s + c + j - 1 + degree)
                for degree, coefficient in enumerate(coefficients)
            )

        value = b0 if k == 0 else mp.mpf("0")
        for ell in range(h + 1):
            m = k + ell
            if m == 0:
                continue
            # (-1)^(m+1) y w (m-1)! L_(m-1)^(-q-m+1)
            for degree in range(m):
                coefficient = (
                    comb(h, ell)
                    * (-1) ** (m + 1 + degree)
                    * factorial(m - 1)
                    // factorial(degree)
                    * int(sp.binomial(-q, m - 1 - degree))
                )
                value += coefficient * moment(s + c + degree)
        matrix[k, 0] = value
    return matrix


def audit(n_scale=1):
    mp.mp.dps = 120
    L = 59 * n_scale
    low = component(n_scale, 1)
    high = component(n_scale, L + 1)
    pencil = mp.inverse(high) * low
    eigenvalues = mp.eig(pencil, left=False, right=False)
    print("N =", n_scale)
    print("det(low)/det(high) =", mp.nstr(mp.det(low) / mp.det(high), 30))
    for value in eigenvalues:
        print(mp.nstr(value, 40))
    print("det(I-T) =", mp.nstr(mp.det(mp.eye(4 * n_scale) - pencil), 40))
    print("det(I+T) =", mp.nstr(mp.det(mp.eye(4 * n_scale) + pencil), 40))


if __name__ == "__main__":
    audit()
