#!/usr/bin/env python3
"""Verify annihilators, top-coefficient extraction, and lattice costs."""

from __future__ import annotations

import math

import sympy as sp


t, X = sp.symbols("t X")


def jet_entry(k: int, b: int, r: int) -> int:
    if k < r:
        return 0
    return math.factorial(k) // math.factorial(k - r) * b ** (k - r)


def raw_jet_matrix(nodes, multiplicities):
    columns = [(b, r) for b, m in zip(nodes, multiplicities) for r in range(m)]
    N = len(columns)
    return sp.Matrix([[jet_entry(k, b, r) for b, r in columns] for k in range(N)])


def confluent_determinant(nodes, multiplicities):
    value = 1
    for m in multiplicities:
        for r in range(m):
            value *= math.factorial(r)
    for i, b in enumerate(nodes):
        for c, m_c in zip(nodes[i + 1 :], multiplicities[i + 1 :]):
            value *= (c - b) ** (multiplicities[i] * m_c)
    return value


def extraction_operator(nodes, multiplicities, index):
    b = nodes[index]
    m_b = multiplicities[index]
    polynomial = (X - b) ** (m_b - 1)
    q_b = 1
    for j, (c, m_c) in enumerate(zip(nodes, multiplicities)):
        if j == index:
            continue
        polynomial *= (X - c) ** m_c
        q_b *= (b - c) ** m_c
    denominator = math.factorial(m_b - 1) * q_b
    return sp.Poly(sp.expand(polynomial), X), denominator


def apply_polynomial_operator(polynomial, function):
    answer = 0
    for (degree,), coefficient in polynomial.terms():
        answer += coefficient * sp.diff(function, t, degree)
    return sp.expand(answer)


def audit():
    nodes = [-2, 0, 3]
    multiplicities = [2, 3, 2]
    N = sum(multiplicities)

    coefficients = {
        (b, r): sp.symbols(f"c_{i}_{r}")
        for i, (b, m) in enumerate(zip(nodes, multiplicities))
        for r in range(m)
    }
    function = sum(
        coefficients[(b, r)] * t**r * sp.exp(b * t)
        for b, m in zip(nodes, multiplicities)
        for r in range(m)
    )

    extraction_data = []
    for index, (b, m_b) in enumerate(zip(nodes, multiplicities)):
        operator, denominator = extraction_operator(nodes, multiplicities, index)
        assert operator.degree() == N - 1
        assert operator.LC() == 1
        recovered = apply_polynomial_operator(operator, function).subs(t, 0) / denominator
        assert sp.simplify(recovered - coefficients[(b, m_b - 1)]) == 0

        integer_coefficients = [int(v) for v in operator.all_coeffs()]
        assert math.gcd(*[abs(v) for v in integer_coefficients]) == 1
        extraction_data.append(
            {
                "node": b,
                "multiplicity": m_b,
                "operator": operator.as_expr(),
                "exact_denominator": abs(denominator),
            }
        )

    matrix = raw_jet_matrix(nodes, multiplicities)
    expected = confluent_determinant(nodes, multiplicities)
    assert abs(int(matrix.det())) == abs(expected)

    top_denominator_product = math.prod(
        abs(extraction_operator(nodes, multiplicities, i)[1])
        for i in range(len(nodes))
    )
    pair_formula = math.prod(math.factorial(m - 1) for m in multiplicities)
    for i, b in enumerate(nodes):
        for j in range(i + 1, len(nodes)):
            pair_formula *= abs(nodes[j] - b) ** (multiplicities[i] + multiplicities[j])
    assert top_denominator_product == pair_formula

    # Uniform consecutive-node formula d_b=(m-1)![b!(s-b)!]^m.
    consecutive = []
    s, m = 5, 4
    c_nodes = list(range(s + 1))
    c_mults = [m] * (s + 1)
    for b in c_nodes:
        _, denominator = extraction_operator(c_nodes, c_mults, b)
        formula = math.factorial(m - 1) * (math.factorial(b) * math.factorial(s - b)) ** m
        assert abs(denominator) == formula
        consecutive.append(formula)

    aggregate_scaling = []
    for D in (10, 20, 40):
        S = D
        uniform_m = D
        vandermonde_log = sum((S - distance) * math.log(distance)
                              for distance in range(1, S))
        fixed_top_log = math.lgamma(uniform_m) + uniform_m * math.lgamma(S)
        all_top_log = S * math.lgamma(uniform_m) + 2 * uniform_m * vandermonde_log
        full_log = (
            S * sum(math.lgamma(r + 1) for r in range(uniform_m))
            + uniform_m**2 * vandermonde_log
        )
        assert fixed_top_log < all_top_log < full_log
        aggregate_scaling.append(
            {
                "D": D,
                "fixed_top_over_D2logD": fixed_top_log / (D**2 * math.log(D)),
                "all_top_over_D3logD": all_top_log / (D**3 * math.log(D)),
                "full_over_D4logD": full_log / (D**4 * math.log(D)),
            }
        )

    return {
        "dimension": N,
        "raw_confluent_determinant": abs(expected),
        "top_extractions": extraction_data,
        "product_of_top_denominators": top_denominator_product,
        "consecutive_uniform_denominators": consecutive,
        "aggregate_scaling": aggregate_scaling,
    }


if __name__ == "__main__":
    print(audit())
    print("PASS: D-module block separation lowers, but does not erase, arithmetic cost")
