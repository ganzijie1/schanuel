#!/usr/bin/env python3
"""Symbolic checks for the generic-point exact-jet/slope boundary."""

from __future__ import annotations

import sympy as sp


def audit(max_degree: int = 8):
    p, q, x = sp.symbols("p q x")

    generic_kernels = []
    for degree in range(max_degree + 1):
        coefficients = sp.symbols(f"a0:{degree + 1}")
        polynomial = sum(coefficients[j] * p**j for j in range(degree + 1))
        equations = sp.Poly(polynomial, p).all_coeffs()
        solution = sp.solve(equations, coefficients, dict=True)
        assert solution == [{coefficient: 0 for coefficient in coefficients}]
        generic_kernels.append((degree, 0))

    moving_matrix = sp.Matrix([[1, q]])
    moving_kernel = sp.Matrix([-q, 1])
    assert moving_matrix * moving_kernel == sp.zeros(1, 1)

    a, b = sp.symbols("a b")
    constant_identity = sp.Poly(a + b * q, q)
    constant_solution = sp.solve(constant_identity.all_coeffs(), (a, b), dict=True)
    assert constant_solution == [{a: 0, b: 0}]

    joint = x - q
    assert joint.subs(x, q) == 0
    frozen = joint.subs(q, p)
    assert frozen == x - p

    return {
        "fixed_Q_polynomial_kernel_dimensions": generic_kernels,
        "moving_kernel": [str(value) for value in moving_kernel],
        "constant_common_kernel_dimension": 0,
        "joint_auxiliary": str(joint),
        "frozen_auxiliary": str(frozen),
    }


if __name__ == "__main__":
    print(audit())
    print("PASS: exact generic-point jets are functional; moving coefficients are not fixed-lattice sections")
