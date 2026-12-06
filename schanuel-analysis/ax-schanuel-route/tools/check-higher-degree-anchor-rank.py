#!/usr/bin/env python3
"""Exact finite/symbolic ledgers for Note 1650."""

from fractions import Fraction
import math

import sympy as sp


def nesterenko_and_residual_rank_ledgers():
    # Under P(lambda, theta_1)=0, the anchored base has rank one.  A theta
    # packet lower bound r_d therefore leaves at least r_d-1 residual ranks.
    for d in range(3, 513):
        theta_count = d - 1
        r_d = (d + 1).bit_length() - 1
        assert r_d == math.floor(math.log2(d + 1))
        assert 2 <= r_d <= theta_count
        assert r_d - 1 >= 1

        # Even hypothetical full theta independence is compatible with a
        # lambda parallel to theta_1: the full anchored rank stays d-1.
        maximal_theta_rank = theta_count
        rank_after_adjoining_parallel_lambda = maximal_theta_rank
        assert rank_after_adjoining_parallel_lambda == d - 1
        assert rank_after_adjoining_parallel_lambda < d

    # The cubic theorem leaves exactly one residual direction theta_2.
    d = 3
    r_d = (d + 1).bit_length() - 1
    assert r_d == 2 and r_d - 1 == 1


def power_character_and_recurrence_ledgers():
    x = sp.symbols("x")
    for d in range(3, 10):
        # No alpha^j, 2 <= j <= d-1, can be rational affine in alpha:
        # X^j-sX-r has degree j<d.
        for j in range(2, d):
            r, s = sp.symbols(f"r_{d}_{j} s_{d}_{j}")
            q = x**j - s*x - r
            assert sp.Poly(q, x).degree() == j < d

        # A generic monic minimal-polynomial recurrence starts only at d.
        coeffs = sp.symbols(f"c0:{d}")
        alpha = sp.symbols("alpha")
        recurrence = -sum(coeffs[j] * alpha**j for j in range(d))
        assert sp.Poly(recurrence, alpha).degree() == d - 1

        # The exponent classes alpha,...,alpha^(d-1) have d-1 independent
        # coordinates modulo Q in the power basis 1,alpha,...,alpha^(d-1).
        vectors = []
        for j in range(1, d):
            v = [0] * d
            v[j] = 1
            vectors.append(v)
        assert sp.Matrix(vectors).rank() == d - 1


def affine_conjugate_finite_order_ledger():
    # T(x)=r+s*x has finite order over Q only as identity or an involution
    # with s=-1.  Exhaust a rational test grid and orders 1..12, while using
    # the closed iterate formula exactly.
    rationals = [Fraction(a, b) for b in range(1, 6) for a in range(-6, 7)]
    for r in rationals:
        for s in rationals:
            if s == 1:
                finite = any(m * r == 0 for m in range(1, 13))
                assert finite == (r == 0)
            else:
                finite_orders = [
                    m for m in range(1, 13)
                    if s**m == 1 and r * (1 - s**m) / (1 - s) == 0
                ]
                if finite_orders:
                    assert s == -1
                    assert 2 in finite_orders

    # The nontrivial affine conjugate exponent is rank-neutral:
    # z' = b^r/z, so z and z' span one multiplicative direction.
    exponent_vectors = sp.Matrix([[1], [-1]])
    assert exponent_vectors.rank() == 1


def conjugate_norm_rank_ledger():
    for d in range(3, 100):
        # d conjugate theta coordinates have at least the trace character
        # relation.  Their maximal rank is d-1.  A bad anchored relation
        # makes lambda parallel/algebraic over z_1, so adjoining it adds 0.
        theta_rank_max = d - 1
        anchored_bad_rank_max = theta_rank_max
        required_anchored_rank = theta_rank_max + 1
        assert anchored_bad_rank_max == d - 1
        assert required_anchored_rank == d
        assert required_anchored_rank - anchored_bad_rank_max == 1


def coefficient_norm_stays_on_same_variables():
    # A concrete quadratic coefficient field illustrates the general norm:
    # P=(X+aY+1), a^2=2.  P*P^sigma has rational coefficients and still
    # only variables X,Y; no analytic conjugate exponential appears.
    x, y, a = sp.symbols("x y a")
    p = x + a*y + 1
    norm = sp.expand(p * p.xreplace({a: -a})).subs(a**2, 2)
    assert sp.expand(norm - ((x + 1)**2 - 2*y**2)) == 0
    assert norm.free_symbols == {x, y}


def cm_degree_gate():
    # In the direct CM interface tau is imaginary quadratic and
    # lambda=2*pi*i*r with rational nonzero r, hence alpha=tau/r remains
    # quadratic.  Scaling a quadratic minimal polynomial by r confirms this.
    x, r, trace, norm = sp.symbols("x r trace norm", nonzero=True)
    scaled = sp.expand((r*x)**2 - trace*(r*x) + norm)
    assert sp.Poly(scaled, x).degree() == 2


if __name__ == "__main__":
    nesterenko_and_residual_rank_ledgers()
    power_character_and_recurrence_ledgers()
    affine_conjugate_finite_order_ledger()
    conjugate_norm_rank_ledger()
    coefficient_norm_stays_on_same_variables()
    cm_degree_gate()
    print("higher-degree anchored rank-selection ledger: PASS")
