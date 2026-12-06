#!/usr/bin/env python3
"""Verify the universal residual factorization of the v=0/1 arm chains."""

from __future__ import annotations

import argparse

import sympy as sp


t, w = sp.symbols("t w")
z = t * w
x = t * w**2


def g(a, r, v):
    return (t**r * w**(a + r) * (2 + z)**r
            * (1 + z)**(-a) * (sp.exp(x) - 1)**v)


def audit(s):
    D = 2 * s + 1
    residual = x * (2 + z) - 2 * (1 + z) * (sp.exp(x) - 1)
    for m in range(1, s + 1):
        upper = g(D - m, m, 0) - 2 * g(D - m - 1, m - 1, 1)
        upper_factor = (t**(m - 1) * w**(D - 2) * (2 + z)**(m - 1)
                        / (1 + z)**(D - m))
        assert sp.simplify(upper - upper_factor * residual) == 0

        lower = g(D - 1 - m, m, 0) - 2 * g(D - m - 2, m - 1, 1)
        lower_factor = (t**(m - 1) * w**(D - 3) * (2 + z)**(m - 1)
                        / (1 + z)**(D - 1 - m))
        assert sp.simplify(lower - lower_factor * residual) == 0

    # The complete t-degree-two initial form is -z*x-x^2.
    tau = sp.symbols("tau")
    scaled = residual.subs(t, tau * t)
    initial = sp.expand(scaled.series(tau, 0, 3).removeO()).coeff(tau, 2)
    assert sp.expand(initial + z * x + x**2) == 0
    polynomials = []
    zz = sp.symbols("zz")
    for m in range(1, s + 1):
        polynomials.extend(((2 + zz)**(m - 1) * (1 + zz)**m,
                            (2 + zz)**(m - 1) * (1 + zz)**(m + 1)))
    cofactor = sp.Matrix([
        [sp.expand(poly).coeff(zz, degree) for poly in polynomials]
        for degree in range(1, 2 * s + 1)
    ])
    assert cofactor.det() == 1
    return {"s": s, "chains_per_branch": s,
            "residual_initial": "-z*x-x^2",
            "chain_cofactor_det": 1}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[1, 2, 3, 4, 5])
    args = parser.parse_args()
    for s in args.s:
        print(audit(s))
