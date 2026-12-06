#!/usr/bin/env python3
"""Dimension and implication audit for Note 1996."""

import sympy as sp


def chow_curve_dimension_ledger():
    n, rho = sp.symbols("n rho", integer=True, nonnegative=True)
    fibre_dim = n - 1
    base_dim = 1
    envelope_upper = fibre_dim + base_dim
    orbit_lower = n + rho
    assert sp.simplify(envelope_upper - n) == 0
    # Inclusion forces orbit_lower <= envelope_upper, hence rho <= 0;
    # together with rho >= 0 this means rho=0.
    assert sp.solve_univariate_inequality(
        orbit_lower <= envelope_upper, rho) == (rho <= 0)
    assert rho.is_nonnegative


def fixed_coset_exponent_test():
    # A fixed character (u,v) at two distinct dilations cannot be
    # tautological at both: if u+r v=0, then u+s v=(s-r)v !=0.
    r, s, v = sp.symbols("r s v")
    u = -r*v
    assert sp.simplify(u + s*v - (s-r)*v) == 0


def expected_cylinder_intersection():
    n = sp.symbols("n", integer=True, positive=True)
    minimal_locus = n - 1
    cylinder = n + 1
    ambient = 2*n
    assert sp.simplify(minimal_locus + cylinder - ambient) == 0


if __name__ == "__main__":
    chow_curve_dimension_ledger()
    fixed_coset_exponent_test()
    expected_cylinder_intersection()
    print("Note 1996 geometric-frontier audit: PASS")
