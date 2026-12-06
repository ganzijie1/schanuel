#!/usr/bin/env python3
"""Exact toy checks for Pluecker kernels and failure of constant descent."""

from __future__ import annotations

import argparse

import sympy as sp


def audit(maximum_power):
    t, x, lam = sp.symbols("t x lambda")

    # Smallest moving kernel line over Q(t).
    matrix = sp.Matrix([[1, t]])
    pluecker = sp.Matrix([-t, 1])
    assert matrix * pluecker == sp.zeros(1, 1)

    # There is no nonzero constant Q-vector in every kernel fibre.
    a, b = sp.symbols("a b")
    identity = sp.Poly(a + b * t, t)
    constant_solutions = sp.solve(identity.all_coeffs(), (a, b), dict=True)
    assert constant_solutions == [{a: 0, b: 0}]

    # Nevertheless the minors give a single Q-defined two-variable function.
    auxiliary = sp.expand(pluecker[0] + pluecker[1] * x)
    assert auxiliary == x - t
    assert auxiliary.subs(x, t) == 0
    assert sp.diff(auxiliary, x).subs(x, t) == 1

    # Row rescaling changes the affine Pluecker vector but not its line.
    scaled = sp.Matrix([[-lam * t], [lam]])
    assert scaled == lam * pluecker
    assert (lam * matrix) * pluecker == sp.zeros(1, 1)

    # Trace/norm of coordinates on a quadratic closed fibre do not preserve
    # the original kernel equation.  Put z^2=d.
    z, d = sp.symbols("z d")
    trace_vector = sp.Matrix([0, 2])
    norm_vector = sp.Matrix([-d, 1])
    quadratic_row = sp.Matrix([[1, z]])
    assert quadratic_row * trace_vector == sp.Matrix([2 * z])
    assert quadratic_row * norm_vector == sp.Matrix([z - d])

    # Norm over the closed cycle z=+-sqrt(d) produces a Q[d]-auxiliary
    # polynomial, but transfers the zeros to that closed cycle.
    closed_norm_auxiliary = sp.expand((x - z) * (x + z)).subs(z**2, d)
    assert closed_norm_auxiliary == x**2 - d

    # Expanding polynomial coefficients of the moving vector gives genuine
    # ground-field coefficients in the joint variables, in every tested
    # degree, but freezing t restores nonconstant fibre coefficients.
    joint_examples = []
    for power in range(1, maximum_power + 1):
        function = sp.expand((x - t) ** power)
        poly = sp.Poly(function, x, t)
        assert all(coefficient.is_Rational for coefficient in poly.coeffs())
        joint_examples.append({"power": power, "terms": len(poly.terms())})

    return {
        "matrix": "[1,t]",
        "pluecker_kernel": [str(entry) for entry in pluecker],
        "constant_kernel_dimension": 0,
        "two_variable_auxiliary": str(auxiliary),
        "row_scaling_weight": 1,
        "coordinate_trace_residual": "2*z",
        "coordinate_norm_residual": "z-d",
        "closed_cycle_norm_auxiliary": str(closed_norm_auxiliary),
        "joint_ground_field_examples": joint_examples,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-power", type=int, default=6)
    args = parser.parse_args()
    print(audit(args.maximum_power))
    print("PASS: K-defined joint auxiliary exists; constant Pluecker descent fails in the moving-line model")
