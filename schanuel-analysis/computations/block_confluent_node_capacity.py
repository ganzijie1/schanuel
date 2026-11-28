"""Exact block-Hermite node capacity and Smith-exponent audit."""

from math import comb, factorial, gcd

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def matrix(additive_levels: int, nodes: list[int], multiplicity: int):
    return sp.Matrix(
        [
            [
                comb(level, derivative) * node ** (level - derivative)
                if derivative <= level
                else 0
                for node in nodes
                for derivative in range(multiplicity)
            ]
            for level in range(additive_levels)
        ]
    )


def vandermonde(values: list[int]):
    result = 1
    for left in range(len(values)):
        for right in range(left + 1, len(values)):
            result *= values[right] - values[left]
    return result


def lcm_upto(bound: int):
    result = 1
    for value in range(1, bound + 1):
        result = result * value // gcd(result, value)
    return result


def hermite_denominator(node_count: int, multiplicity: int):
    """A common denominator for all consecutive-node Hermite basis polynomials."""
    factorial_part = factorial(max(0, node_count - 1)) ** multiplicity
    local_inverse_part = lcm_upto(node_count - 1) ** max(0, multiplicity - 1)
    return factorial_part * local_inverse_part


def cardinal_hermite_basis(node_count: int, multiplicity: int):
    x, y = sp.symbols("x y")
    basis = []
    for node in range(node_count):
        quotient = sp.sympify(sp.prod(
            (x - other) ** multiplicity
            for other in range(node_count)
            if other != node
        ))
        normalized = quotient / quotient.subs(x, node)
        local = sp.expand(normalized.subs(x, node + y))
        reciprocal = sp.series(1 / local, y, 0, multiplicity).removeO()
        for derivative in range(multiplicity):
            truncated = sum(
                reciprocal.coeff(y, degree) * y**degree
                for degree in range(multiplicity - derivative)
            )
            basis.append(
                sp.Poly(
                    sp.expand(
                        (x - node) ** derivative
                        * normalized
                        * truncated.subs(y, x - node)
                    ),
                    x,
                )
            )
    return x, basis


def audit_dual_vectors(square: sp.Matrix, node_count: int, multiplicity: int):
    dimension = node_count * multiplicity
    denominator = hermite_denominator(node_count, multiplicity)
    x, basis = cardinal_hermite_basis(node_count, multiplicity)
    for row in range(dimension):
        dual = sp.Matrix(
            [int(denominator * polynomial.coeff_monomial(x**row)) for polynomial in basis]
        )
        assert square * dual == denominator * sp.eye(dimension)[:, row]


def audit_truncated_right_inverse(node_count: int, multiplicity: int, row_count: int):
    dimension = node_count * multiplicity
    assert 1 <= row_count <= dimension
    square = matrix(dimension, list(range(node_count)), multiplicity)
    denominator = hermite_denominator(node_count, multiplicity)
    padded = sp.zeros(dimension, row_count)
    padded[:row_count, :] = sp.eye(row_count)
    right_inverse = square.inv() * padded
    integral = right_inverse * denominator
    assert all(value.q == 1 for value in integral)
    truncated = square[:row_count, :]
    assert truncated * integral == denominator * sp.eye(row_count)


def audit(node_count: int, multiplicity: int):
    levels = node_count * multiplicity
    nodes = list(range(node_count))
    square = matrix(levels, nodes, multiplicity)
    determinant = int(square.det())
    expected = vandermonde(nodes) ** (multiplicity**2)
    assert abs(determinant) == abs(expected)
    assert matrix(levels - 1, nodes, multiplicity).rank() == levels - 1
    assert matrix(levels + 1, nodes, multiplicity).rank() == levels
    normal = smith_normal_form(square, domain=ZZ)
    smith = [abs(int(normal[index, index])) for index in range(levels)]
    denominator_bound = hermite_denominator(node_count, multiplicity)
    assert denominator_bound % smith[-1] == 0
    audit_dual_vectors(square, node_count, multiplicity)
    result = {
        "nodes": node_count,
        "multiplicity": multiplicity,
        "dimension": levels,
        "determinant": determinant,
        "expected_absolute": abs(expected),
        "largest_smith": smith[-1],
        "hermite_denominator": denominator_bound,
        "bound_ratio": denominator_bound // smith[-1],
        "smith": smith,
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    for node_count in range(1, 5):
        for multiplicity in range(1, 5):
            audit(node_count, multiplicity)
            for retained_rows in range(1, node_count * multiplicity + 1):
                audit_truncated_right_inverse(
                    node_count, multiplicity, retained_rows
                )
