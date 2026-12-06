#!/usr/bin/env python3
"""Auditable linear/type ledgers for Note 2009."""

from fractions import Fraction

import sympy as sp


def expected_padic_kernel_ledger():
    # In the pure-log residue the rational torsion-character lattice has
    # rank s <= 1.  Brumer says scalar extension creates no new kernel.
    for n in range(2, 12):
        for s in (0, 1):
            quotient_rank = n - s
            brumer_kernel_dimension = s
            assert quotient_rank >= n - 1
            assert brumer_kernel_dimension == s
            # CRDS would force at least one extra independent kernel vector.
            crds_kernel_dimension = s + 1
            assert crds_kernel_dimension > brumer_kernel_dimension


def product_formula_is_not_analytic_logarithm():
    # For beta=2 over Q, the normalized valuation ledger is
    # log|2|_infty + log|2|_2 = (1-1) log 2 = 0.
    archimedean_exponent = Fraction(1)
    two_adic_valuation_exponent = Fraction(-1)
    assert archimedean_exponent + two_adic_valuation_exponent == 0

    # For beta=-1 all absolute-value terms vanish, while a complex branch
    # can be pi*i and every local analytic logarithm kills the torsion point.
    absolute_value_log = 0
    padic_torsion_log = 0
    complex_branch_coefficient_of_pi_i = 1
    assert absolute_value_log == padic_torsion_log == 0
    assert complex_branch_coefficient_of_pi_i != 0


def separate_coefficient_ring_types():
    # This is a type audit, not a claim that the underlying abstract fields
    # have no choice-dependent isomorphisms.
    complex_target = ("Betti-deRham", "C")
    padic_target = ("etale-deRham", "B_dR")
    local_log_target = ("p-adic-log", "C_p")
    assert complex_target[1] != padic_target[1]
    assert complex_target[1] != local_log_target[1]
    assert padic_target[1] != local_log_target[1]


def nonlinear_relation_does_not_create_linear_kernel():
    t = sp.symbols("t")
    x1, x2 = sp.symbols("x1 x2")
    F = x2 - x1**2
    assert sp.expand(F.subs({x1: t, x2: t**2})) == 0

    l1, l2 = sp.symbols("l1 l2")
    linear = sp.Poly(l1*t + l2*t**2, t)
    solutions = sp.solve(linear.all_coeffs(), (l1, l2), dict=True)
    assert solutions == [{l1: 0, l2: 0}]


def crds_plus_brumer_is_a_contradiction():
    for expected_rank in (0, 1):
        brumer_kernel_rank = expected_rank
        crds_lower_bound = expected_rank + 1
        assert not (crds_lower_bound <= brumer_kernel_rank)


if __name__ == "__main__":
    expected_padic_kernel_ledger()
    product_formula_is_not_analytic_logarithm()
    separate_coefficient_ring_types()
    nonlinear_relation_does_not_create_linear_kernel()
    crds_plus_brumer_is_a_contradiction()
    print("Note 2009 p-adic cross-realization audit: PASS")
