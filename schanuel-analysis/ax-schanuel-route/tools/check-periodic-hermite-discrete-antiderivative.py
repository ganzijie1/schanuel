#!/usr/bin/env python3
"""Exact audit of Note 1534's discrete-antiderivative model."""

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import factorial
from pathlib import Path

import sympy as sp

HERE = Path(__file__).parent
SPEC = spec_from_file_location(
    "periodic_analyzer", HERE / "analyze-periodic-hermite-ferrers-minors.py"
)
AN = module_from_spec(SPEC)
SPEC.loader.exec_module(AN)

K = sp.symbols("K")


def to_sympy(poly):
    return sp.Poly(
        sum(
            sp.Rational(int(poly[j].numerator), int(poly[j].denominator)) * K**j
            for j in range(len(poly))
        ),
        K,
        domain=sp.QQ,
    )


def hermite_basis(s, m, r):
    D = s + m - 1
    x = AN.fmpq_poly([0, 1])
    return to_sympy(
        AN.periodic_hermite(
            D, s, r, x, AN.fmpq_poly([]), AN.fmpq_poly([1]),
            lambda z: AN.fmpq(z.numerator, z.denominator), None,
        )
    )


def delta(poly):
    return sp.Poly(poly.as_expr().subs(K, K + 1) - poly.as_expr(), K, domain=sp.QQ)


def discrete_primitive(poly):
    """H(0)=0 and Delta H=poly, using Bernoulli polynomials."""
    expr = 0
    for (j,), coefficient in poly.terms():
        expr += coefficient * sp.bernoulli(j + 1, K) / (j + 1)
    expr = sp.expand(expr - expr.subs(K, 0))
    return sp.Poly(expr, K, domain=sp.QQ)


def audit(s_max=5, m_max=7):
    cases = 0
    for s in range(1, s_max + 1):
        for m in range(2, m_max + 1):
            W = sp.Poly(
                sp.prod((K - k) ** m for k in range(s)), K, domain=sp.QQ
            )
            quotient_rows = []
            basis = [hermite_basis(s, m, r) for r in range(m)]

            assert basis[0] == sp.Poly(1, K, domain=sp.QQ)
            for r in range(1, m):
                q, rem = sp.div(delta(basis[r]), W, domain=sp.QQ)
                assert rem.is_zero
                assert q.degree() <= m - 2
                quotient_rows.append([q.nth(j) for j in range(m - 1)])

            quotient_matrix = sp.Matrix(quotient_rows)
            assert quotient_matrix.det() != 0

            for d in range(m - 1):
                target = sp.Poly(W.as_expr() * K**d, K, domain=sp.QQ)
                H = discrete_primitive(target)
                assert delta(H) == target
                assert H.degree() == s * m + d + 1
                assert H.LC() == sp.Rational(1, s * m + d + 1)

                A = sp.rem(H, sp.Poly(K**m, K), domain=sp.QQ)
                rebuilt = sp.Poly(0, K, domain=sp.QQ)
                for r in range(m):
                    rebuilt += basis[r].mul_ground(A.nth(r) * factorial(r))
                assert rebuilt == H
                cases += 1
    print(f"PASS: {cases} exact discrete-antiderivative reconstructions")
    print("      and every periodic-Hermite quotient basis was invertible")


if __name__ == "__main__":
    audit()

