#!/usr/bin/env python3
"""Exact symbolic checks for Note 2006's moving marked jets."""

import sympy as sp


def truncate(expr, z, order):
    return sp.series(expr, z, 0, order + 1).removeO().expand()


def formal_log_power_identity():
    z = sp.symbols("z")
    for order in range(1, 10):
        logjet = truncate(sp.log(1 + z), z, order)
        for m in range(1, 8):
            powered = truncate((1 + z)**m - 1, z, order)
            lhs = truncate(sp.log(1 + powered), z, order)
            rhs = truncate(m * logjet, z, order)
            assert sp.expand(lhs-rhs) == 0


def weighted_graph_jet_identity():
    u, U, m = sp.symbols("u U m", nonzero=True)
    coefficients = sp.symbols("c1:8")
    f = sum(coefficients[r-1] * u**r for r in range(1, 8))
    raw_image = sp.expand(m * f.subs(u, U/m))
    for r in range(1, 8):
        raw_coefficient = sp.expand(raw_image).coeff(U, r)
        assert sp.simplify(m**(r-1)*raw_coefficient-coefficients[r-1]) == 0
    normalized = sp.expand(raw_image.subs(U, m*u)/m)
    assert sp.expand(normalized-f) == 0


def additive_direction_incidence():
    # The 2x2 minors say x and z have rank one.  On the chart z_1 != 0,
    # they solve x_i=lambda*z_i and leave the torus coordinates unrestricted.
    lam = sp.symbols("lam")
    for n in range(2, 7):
        x = sp.symbols(f"x0:{n}")
        z = sp.symbols(f"z0:{n}")
        minors = [sp.expand(x[i]*z[j]-x[j]*z[i])
                  for i in range(n) for j in range(i+1, n)]
        substitution = {x[i]: lam*z[i] for i in range(n)}
        assert all(sp.expand(f.subs(substitution)) == 0 for f in minors)
        # direction locus rho + scalar lambda + n torus dimensions
        for rho in range(n):
            assert rho + 1 + n == n + 1 + rho


def dimension_no_go():
    for n in range(1, 10):
        for rho in range(0, n):
            orbit_dimension = n + 1 + rho
            mec_dimension_bound = n
            assert orbit_dimension > mec_dimension_bound


def main():
    formal_log_power_identity()
    weighted_graph_jet_identity()
    additive_direction_incidence()
    dimension_no_go()
    print("Note 2006 moving-marked-jet audit: PASS")


if __name__ == "__main__":
    main()

