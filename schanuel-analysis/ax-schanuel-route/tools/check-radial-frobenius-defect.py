#!/usr/bin/env python3
"""Exact finite checks for Note 1781's restricted-power formula."""

from __future__ import annotations

import sympy as sp
import math


X = sp.symbols("X")


def touchard(k: int) -> sp.Expr:
    t = sp.Integer(1)
    for _ in range(k):
        t = sp.expand(X * (t + sp.diff(t, X)))
    return t


def deriv_on_monomial(a: int, b: int) -> dict[tuple[int, int], int]:
    # R(X^a Y^b) = a X^a Y^b + b X^(a+1) Y^b.
    return {(a, b): a, (a + 1, b): b}


def add_term(poly: dict[tuple[int, int], int], key, value, p):
    poly[key] = (poly.get(key, 0) + value) % p
    if poly[key] == 0:
        del poly[key]


def apply_r(poly: dict[tuple[int, int], int], p: int):
    out: dict[tuple[int, int], int] = {}
    for (a, b), c in poly.items():
        for key, value in deriv_on_monomial(a, b).items():
            add_term(out, key, c * value, p)
    return out


def check():
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        t = sp.Poly(touchard(p) - X - X**p, X, modulus=p)
        assert t.is_zero

        for a in range(0, 5):
            for b in range(-3, 4):
                lhs = {(a, b): 1}
                for _ in range(p):
                    lhs = apply_r(lhs, p)
                rhs: dict[tuple[int, int], int] = {}
                # R plus X^p Y d/dY.
                for key, value in deriv_on_monomial(a, b).items():
                    add_term(rhs, key, value, p)
                add_term(rhs, (a + p, b), b, p)
                assert lhs == rhs, (p, a, b, lhs, rhs)

    # The restricted iterates V_k have a Moore coefficient matrix.
    # Independent coordinate indeterminates make its determinant nonzero.
    for p in (2, 3, 5):
        for n in range(1, 5):
            xs = sp.symbols(f"x0:{n}")
            moore = sp.Matrix([[xs[i] ** (p**k) for i in range(n)]
                               for k in range(1, n + 1)])
            determinant = sp.expand(moore.det())
            assert determinant != 0

    x, y = sp.symbols("x y")
    for p in (2, 3, 5, 7):
        rank_two = sp.det(sp.Matrix([[x**p, y**p],
                                     [x**(p*p), y**(p*p)]]))
        difference = rank_two - (x * y**p - x**p * y) ** p
        assert sp.Poly(difference, x, y, modulus=p).is_zero

    # Finite-place size loss of the p-adic exponential.  These values are
    # evidence for the standard asymptotic sum_{p<=x} log(p)/(p-1)~log x.
    losses = []
    for bound in (100, 1000, 10000):
        loss = sum(math.log(p) / (p - 1) for p in list(sp.primerange(2, bound + 1)))
        losses.append((bound, loss, loss / math.log(bound)))
    assert all(losses[i + 1][1] > losses[i][1]
               for i in range(len(losses) - 1))
    assert losses[-1][2] > 0.9
    return losses


if __name__ == "__main__":
    losses = check()
    print("PASS: R^p = R + X^p Y d/dY on Laurent monomials")
    print("PASS: the generic restricted closure has all toric Euler fields")
    print("CONSEQUENCE: the minimal p-closed envelope is the full cylinder")
    print("A-ANALYTIC LOSS:", losses)
