#!/usr/bin/env python3
"""Symbolic audit of trace/norm and closed-point specialization obstacles."""

from __future__ import annotations

import argparse

import sympy as sp


def multiplication_matrix(a, b, x):
    """Multiplication by a+b*z in Q(x)[z]/(z^2-x), basis (1,z)."""
    return sp.Matrix([[a, b * x], [b, a]])


def audit(search_bound):
    x, z = sp.symbols("x z")
    relation = z**2 - x

    mult_z = multiplication_matrix(0, 1, x)
    assert mult_z.trace() == 0
    assert mult_z.det() == -x

    mult_one_plus_z = multiplication_matrix(1, 1, x)
    assert mult_one_plus_z.trace() == 2
    assert sp.expand(mult_one_plus_z.det()) == 1 - x

    # Trace can be repaired by a multiplier, but the result is still a
    # nonconstant base function at the generic point.
    mult_z_squared = mult_z * mult_z
    assert mult_z_squared == x * sp.eye(2)
    assert mult_z_squared.trace() == 2 * x

    # A closed specialization avoiding the discriminant and the two norm
    # zero loci exists effectively, but its value is unrelated to generic x.
    admissible = [a for a in range(1, search_bound + 1)
                  if (-a) != 0 and (1 - a) != 0]
    assert admissible
    chosen = admissible[0]
    specialized_polynomial = sp.Poly(z**2 - chosen, z)
    assert specialized_polynomial.discriminant() != 0
    assert (-x).subs(x, chosen) != 0

    # The norm is a genuine nonzero polynomial, not a constant algebraic
    # number at the generic point.
    norm_z = sp.Poly(-x, x)
    assert norm_z.degree() == 1
    assert not norm_z.is_ground

    return {
        "extension": "Q(x)[z]/(z^2-x)",
        "trace_z": str(mult_z.trace()),
        "norm_z": str(mult_z.det()),
        "trace_z_squared": str(mult_z_squared.trace()),
        "norm_one_plus_z": str(mult_one_plus_z.det()),
        "closed_specialization": chosen,
        "specialized_equation": str(specialized_polynomial.as_expr()),
        "generic_norm_is_nonconstant": True,
        "closed_value_retains_generic_point": False,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--search-bound", type=int, default=20)
    args = parser.parse_args()
    print(audit(args.search_bound))
    print("PASS: trace death, transcendental norm, and unrelated closed specialization audited")
