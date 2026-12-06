#!/usr/bin/env python3
"""Exact toy audits for constant regulators and their scaling weights."""

from __future__ import annotations

import argparse

import sympy as sp


def audit(maximum_degree):
    x, z, lam, t, r = sp.symbols("x z lambda t r")

    # Norm and discriminant in Q(lambda,x)[z]/(z^2-x) for c=lambda*z.
    multiplication = sp.Matrix([[0, lam * x], [lam, 0]])
    norm = sp.factor(multiplication.det())
    assert norm == -lam**2 * x
    minimal_polynomial = z**2 - lam**2 * x
    discriminant = sp.discriminant(minimal_polynomial, z)
    assert discriminant == 4 * lam**2 * x

    # A genuine constant resultant after choosing the closed point t=r.
    resultant = sp.factor(sp.resultant(lam * t, t - r, t))
    assert resultant in (lam * r, -lam * r)
    assert resultant.subs({lam: 1, r: 2}) != 0

    # There is no nonconstant polynomial invariant of a one-dimensional
    # vector under every scalar lambda.  Coefficient comparison forces all
    # positive weights to vanish.
    scalar = sp.symbols("s")
    coefficients = sp.symbols(f"a0:{maximum_degree + 1}")
    polynomial = sum(coefficients[i] * scalar**i
                     for i in range(maximum_degree + 1))
    scaled_difference = sp.Poly(
        sp.expand(polynomial.subs(scalar, lam * scalar) - polynomial),
        scalar, lam,
    )
    equations = list(scaled_difference.coeffs())
    solution = sp.solve(equations, coefficients[1:], dict=True)
    assert solution and all(solution[0].get(coefficients[i], None) == 0
                            for i in range(1, maximum_degree + 1))

    # Toy determinant/torsion: a based acyclic map [K --a--> K] produces a;
    # rescaling source/target bases changes its coordinate by their ratio.
    a, source_scale, target_scale = sp.symbols("a source_scale target_scale")
    based_torsion = a * source_scale / target_scale
    assert sp.simplify(based_torsion / a) == source_scale / target_scale

    return {
        "norm_lambda_z": str(norm),
        "discriminant": str(discriminant),
        "closed_point_resultant": str(resultant),
        "resultant_at_lambda1_r2": str(resultant.subs({lam: 1, r: 2})),
        "scaling_invariants_through_degree": maximum_degree,
        "only_weight_zero_polynomial_invariants": True,
        "based_determinant_scale": str(source_scale / target_scale),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-degree", type=int, default=8)
    args = parser.parse_args()
    print(audit(args.maximum_degree))
    print("PASS: constant resultant exists only with choices; regulator weights audited")
