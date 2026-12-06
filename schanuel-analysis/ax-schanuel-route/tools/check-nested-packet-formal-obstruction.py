"""Finite symbolic audits for Note 1730; this does not prove G3."""

from __future__ import annotations

import math
import sympy as sp


z, x, y = sp.symbols("z x y")


def finite_sample_polynomial(order: int) -> sp.Poly:
    return sp.Poly(
        sp.prod(z - (1 + sp.Rational(1, j)) for j in range(1, order + 1)),
        z,
    )


def check_descending_sample_ideals() -> None:
    previous = finite_sample_polynomial(1)
    for order in range(2, 10):
        current = finite_sample_polynomial(order)
        quotient, remainder = sp.div(current, previous)
        assert remainder == 0
        assert quotient == sp.Poly(z - (1 + sp.Rational(1, order)), z)
        assert current.degree() == previous.degree() + 1
        previous = current

    # No polynomial of degree <=D can vanish at D+1 distinct samples.
    for degree in range(1, 8):
        points = [1 + sp.Rational(1, j) for j in range(1, degree + 2)]
        vandermonde = sp.Matrix([[point**power for power in range(degree + 1)]
                                 for point in points])
        assert vandermonde.rank() == degree + 1


def check_drifting_projective_vectors() -> None:
    # e_M in a growing coordinate box truncates to zero, so its projective
    # class has no compatible predecessor.
    for dimension in range(2, 10):
        vector = sp.zeros(dimension + 1, 1)
        vector[dimension, 0] = 1
        truncation = vector[:dimension, :]
        assert truncation == sp.zeros(dimension, 1)


def taylor_polynomial(order: int) -> sp.Expr:
    return sum(x**k / sp.factorial(k) for k in range(order + 1))


def check_compatible_non_algebraic_formal_graph() -> None:
    for order in range(0, 9):
        old = y - taylor_polynomial(order)
        new = y - taylor_polynomial(order + 1)
        difference = sp.Poly(sp.expand(new - old), x, y)
        assert difference.as_expr() == -x**(order + 1) / sp.factorial(order + 1)

    # For bidegree <=d, the functions x^i exp(jx) are independent.  Their
    # derivatives through the confluent-Vandermonde size have full rank.
    for degree in range(1, 5):
        columns = [(i, j) for j in range(degree + 1)
                   for i in range(degree + 1)]
        size = len(columns)
        matrix = sp.zeros(size, size)
        for derivative in range(size):
            for column, (power, frequency) in enumerate(columns):
                if derivative < power:
                    entry = 0
                elif derivative == power:
                    entry = sp.factorial(derivative)
                elif frequency == 0:
                    entry = 0
                else:
                    entry = (sp.factorial(derivative)
                             * frequency ** (derivative - power)
                             / sp.factorial(derivative - power))
                matrix[derivative, column] = entry
        assert matrix.rank() == size


def check_fixed_support_stabilization() -> None:
    # E=<1,z,...,z^D>.  Exact evaluation kernels form a descending chain in
    # one fixed space and stabilize at zero after D+1 distinct samples.
    for degree in range(1, 8):
        dimensions = []
        for samples in range(0, degree + 4):
            if samples == 0:
                rank = 0
            else:
                points = [1 + sp.Rational(1, j) for j in range(1, samples + 1)]
                evaluation = sp.Matrix(
                    [[point**power for power in range(degree + 1)]
                     for point in points]
                )
                rank = evaluation.rank()
            dimensions.append((degree + 1) - rank)
        assert all(a >= b for a, b in zip(dimensions, dimensions[1:]))
        assert dimensions[degree + 1:] == [0, 0, 0]


def check_dependency_boundary() -> None:
    required_for_formal_route = {
        "same_inverse_limit_vector",
        "exact_ambient_incidence",
        "formal_ideal_height",
        "qbar_descent",
        "effective_algebraization",
        "global_dimension_control",
    }
    current_packet = {
        "finite_kernel_vectors",
        "pluecker_residual_nonvanishing",
        "growing_degree_height_bounds",
    }
    assert not required_for_formal_route.issubset(current_packet)
    assert "effective_algebraization" not in current_packet


if __name__ == "__main__":
    check_descending_sample_ideals()
    check_drifting_projective_vectors()
    check_compatible_non_algebraic_formal_graph()
    check_fixed_support_stabilization()
    check_dependency_boundary()
    print("PASS: nested-packet and formal-algebraization obstructions checked")
    print("SCOPE: finite symbolic examples only; no envelope and no G3")
