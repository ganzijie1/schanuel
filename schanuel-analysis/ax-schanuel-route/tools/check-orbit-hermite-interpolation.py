#!/usr/bin/env python3
"""Finite symbolic checks for Note 1660."""

import math

import sympy as sp


def derivative_formula():
    z, lam, alpha = sp.symbols("z lambda alpha", nonzero=True)
    for a in range(5):
        for i in range(3):
            for j in range(3):
                beta = i + j * alpha
                f = z**a * sp.exp(beta * z)
                for t in range(6):
                    rhs = sp.exp(beta * z) * sum(
                        sp.binomial(t, s)
                        * sp.factorial(a) / sp.factorial(a - s)
                        * z ** (a - s)
                        * beta ** (t - s)
                        for s in range(min(a, t) + 1)
                    )
                    assert sp.simplify(sp.diff(f, z, t) - rhs) == 0
                    hasse = sp.exp(beta * z) * sum(
                        sp.binomial(a, s)
                        * z ** (a - s)
                        * beta ** (t - s) / sp.factorial(t - s)
                        for s in range(min(a, t) + 1)
                    )
                    assert sp.simplify(sp.diff(f, z, t) / sp.factorial(t) - hasse) == 0


def wronskian_full_rank():
    z = sp.symbols("z")
    # Small exact instances with distinct rational frequencies.
    for frequencies in ([1, 3], [0, 2, 5]):
        for A in range(3):
            fs = [z**a * sp.exp(beta * z) for beta in frequencies for a in range(A + 1)]
            W = sp.wronskian(fs, z)
            assert sp.simplify(W) != 0
            assert sp.simplify(W.subs(z, 0)) != 0


def centre_confluent_vandermonde():
    lam = sp.Integer(2)
    for qs in ([2, 3], [1, 2, 4]):
        for A in range(3):
            cols = [(q, a) for q in qs for a in range(A + 1)]
            matrix = sp.Matrix(
                [[lam**a * n**a * q**n for q, a in cols] for n in range(len(cols))]
            )
            assert matrix.det() != 0


def anisotropic_ledger():
    for A in range(1, 8):
        for I in range(1, 8):
            for J in range(1, 5):
                for S in range(1, 6):
                    columns = (A + 1) * (I + 1) * (J + 1)
                    lambda_degree = A
                    theta_degree = S * J
                    norm_degree_scale = A + S * J
                    assert columns > 0
                    assert norm_degree_scale == lambda_degree + theta_degree
                    # Sum_{n=0}^S (A+nJ), the raw multicentre degree cost.
                    summed = (S + 1) * A + J * S * (S + 1) // 2
                    assert summed >= S * A
                    assert summed >= J * S * S // 2


def contact_is_preserved():
    u = sp.symbols("u")
    for n in range(1, 10):
        poly = sp.expand((1 + u) ** n - 1)
        assert poly.subs(u, 0) == 0
        assert sp.diff(poly, u).subs(u, 0) == n
        assert sp.Poly(poly, u).terms()[-1][0] == (1,)


if __name__ == "__main__":
    derivative_formula()
    wronskian_full_rank()
    centre_confluent_vandermonde()
    anisotropic_ledger()
    contact_is_preserved()
    print("orbit Hermite interpolation ledger: PASS")
