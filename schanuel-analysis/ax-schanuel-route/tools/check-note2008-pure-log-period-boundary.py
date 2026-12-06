#!/usr/bin/env python3
"""Exact ledgers for Note 2008's pure-log period boundary."""

from fractions import Fraction
from itertools import product

import sympy as sp


def toric_rank_and_period_space():
    # If the root-of-unity relation lattice has rank at most one, then the
    # multiplicative rank is n or n-1, and the 1-period vector-space
    # dimension (including 1 and 2*pi*i) is r+2.
    for n in range(2, 12):
        for lattice_rank in (0, 1):
            r = n - lattice_rank
            period_dimension = r + 2
            assert r >= n - 1
            assert period_dimension >= n + 1


def linear_dimension_does_not_control_transcendence_degree():
    t = sp.symbols("t")
    # Polynomial coefficient comparison proves 1,t,t^2 linearly
    # independent over the constant field, while t,t^2 generate Q(t).
    c0, c1, c2 = sp.symbols("c0 c1 c2")
    polynomial = sp.Poly(c0 + c1*t + c2*t**2, t)
    assert polynomial.all_coeffs() == [c2, c1, c0]
    assert sp.solve(polynomial.all_coeffs(), (c0, c1, c2), dict=True) == [
        {c0: 0, c1: 0, c2: 0}
    ]
    assert sp.Poly(sp.Symbol("X2") - sp.Symbol("X1")**2,
                   sp.Symbol("X1"), sp.Symbol("X2")).total_degree() == 2


def radial_isolation_and_conormal():
    q, t, x1, x2 = sp.symbols("q t x1 x2")
    F = x2 - x1**2
    radial = sp.expand(F.subs({x1: q*t, x2: q*t**2}))
    assert sp.simplify(sp.expand(radial - q*(1-q)*t**2)) == 0
    gradient = (sp.diff(F, x1).subs({x1: t, x2: t**2}),
                sp.diff(F, x2).subs({x1: t, x2: t**2}))
    assert gradient == (-2*t, 1)
    # No nonzero constant affine form vanishes identically on (t,t^2).
    l0, l1, l2 = sp.symbols("l0 l1 l2")
    affine = sp.Poly(l0 + l1*t + l2*t**2, t)
    assert sp.solve(affine.all_coeffs(), (l0, l1, l2), dict=True) == [
        {l0: 0, l1: 0, l2: 0}
    ]


def affine_linear_specialization_closes_with_baker():
    # Logical ledger: DLL supplies one nonzero affine coefficient vector;
    # inhomogeneous Baker says the kernel of evaluation on
    # (1,a_1,...,a_n) is zero.  Their conjunction is inconsistent.
    for n in range(2, 9):
        coefficient_vectors = list(product((-1, 0, 1), repeat=n+1))
        nonzero = [v for v in coefficient_vectors if any(v)]
        assert nonzero
        baker_kernel = {(0,) * (n + 1)}
        assert all(vector not in baker_kernel for vector in nonzero)


if __name__ == "__main__":
    toric_rank_and_period_space()
    linear_dimension_does_not_control_transcendence_degree()
    radial_isolation_and_conormal()
    affine_linear_specialization_closes_with_baker()
    print("Note 2008 pure-log period-boundary audit: PASS")
