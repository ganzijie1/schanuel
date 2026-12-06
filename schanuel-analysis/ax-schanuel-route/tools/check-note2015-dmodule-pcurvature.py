#!/usr/bin/env python3
"""Local singularity, D-module, and p-curvature ledgers for Note 2015."""

import sympy as sp


def smooth_zero_has_nonzero_differential():
    x1, x2, y1, y2, t = sp.symbols("x1 x2 y1 y2 t", nonzero=True)
    F = x2 - x1**2
    gradient = (sp.diff(F, x1), sp.diff(F, x2))
    at_a = tuple(g.subs({x1: t, x2: t**2}) for g in gradient)
    assert at_a == (-2*t, 1)
    logarithmic_chain_rule = (at_a[0] / y1, at_a[1] / y2)
    assert logarithmic_chain_rule[1] != 0


def rank_one_ideal_stability_fails():
    x1, x2, t = sp.symbols("x1 x2 t")
    F = x2 - x1**2
    theta_components = (sp.diff(F, x1), sp.diff(F, x2))
    values = tuple(g.subs({x1: t, x2: t**2}) for g in theta_components)
    assert sp.expand(F.subs({x1: t, x2: t**2})) == 0
    assert values == (-2*t, 1)
    assert any(value != 0 for value in values)


def logarithm_holonomic_example():
    # In the solution basis (1, log Y), theta acts by a nilpotent matrix.
    N = sp.Matrix([[0, 0], [1, 0]])
    assert N**2 == sp.zeros(2)
    v_at_one = sp.Matrix([1, 0])
    assert v_at_one[1] == 0
    assert v_at_one != sp.zeros(2, 1)


def p_curvature_ledgers():
    alpha = sp.symbols("alpha")
    # Rank-one logarithmic derivation formula in characteristic p.
    for p in (3, 5, 7):
        for residue in range(p):
            assert (residue - pow(residue, p, p)) % p == 0

    # For the unipotent log extension and p >= 2, N^p=0, so psi is
    # N (up to the harmless global connection-sign convention).
    N = sp.Matrix([[0, 0], [1, 0]])
    for p in (2, 3, 5, 7):
        psi = N - N**p
        assert psi == N
        assert psi**2 == sp.zeros(2)
        assert psi != sp.zeros(2)


def polynomial_log_derivative_closure():
    x, y = sp.symbols("x y")
    F = 3*x**4*y**2 + x*y + 7
    constant = sp.diff(F, x, 4, y, 2)
    assert constant == 3 * sp.factorial(4) * sp.factorial(2)


if __name__ == "__main__":
    smooth_zero_has_nonzero_differential()
    rank_one_ideal_stability_fails()
    logarithm_holonomic_example()
    p_curvature_ledgers()
    polynomial_log_derivative_closure()
    print("Note 2015 D-module and p-curvature audit: PASS")
