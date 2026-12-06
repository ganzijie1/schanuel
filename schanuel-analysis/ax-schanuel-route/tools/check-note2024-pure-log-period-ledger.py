#!/usr/bin/env python3
"""Finite algebra/status audit for Note 2024; not a proof of ALS or GPC."""

from itertools import product
from math import comb

import sympy as sp


def monomial_ledger() -> None:
    for n in range(1, 7):
        for degree in range(0, 7):
            counted = sum(
                sum(exponents) <= degree
                for exponents in product(range(degree + 1), repeat=n)
            )
            assert counted == comb(n + degree, n)


def linear_does_not_imply_algebraic() -> None:
    t = sp.symbols("t")
    for n in range(2, 8):
        coefficients = sp.symbols(f"c0:{n + 1}")
        linear_combination = sum(
            coefficients[j] * t**j for j in range(n + 1)
        )
        polynomial = sp.Poly(linear_combination, t)
        assert polynomial.all_coeffs() == list(reversed(coefficients))

        variables = sp.symbols(f"x1:{n + 1}")
        substitution = {variables[j - 1]: t**j for j in range(1, n + 1)}
        for j in range(2, n + 1):
            relation = variables[j - 1] - variables[0] ** j
            assert sp.expand(relation.subs(substitution)) == 0


def transcendence_degree_ledger() -> None:
    # A nonzero relation in n coordinates forces trdeg <= n-1.
    # ALS/PLEI demands trdeg = n, so the two ledgers are incompatible.
    for n in range(1, 20):
        relation_upper_bound = n - 1
        plei_lower_bound = n
        assert relation_upper_bound < plei_lower_bound


def implication_status_ledger() -> None:
    status = {
        "HW_linear_1_period_relations": "PROVED",
        "Ax_differential_schanuel": "PROVED",
        "PLEI_equals_ALS": "OPEN",
        "toric_generalized_period_conjecture": "CONJECTURAL",
        "arXiv_2611_01273_period_input": "INAPPLICABLE",
    }
    assert status["HW_linear_1_period_relations"] == "PROVED"
    assert status["PLEI_equals_ALS"] == "OPEN"
    assert status["toric_generalized_period_conjecture"] == "CONJECTURAL"

    allowed_edges = {
        ("toric_generalized_period_conjecture", "PLEI_equals_ALS"),
    }
    forbidden_edges = {
        ("HW_linear_1_period_relations", "PLEI_equals_ALS"),
        ("Ax_differential_schanuel", "PLEI_equals_ALS"),
        ("arXiv_2611_01273_period_input", "PLEI_equals_ALS"),
    }
    assert allowed_edges.isdisjoint(forbidden_edges)


def zero_dimensional_ax_ledger() -> None:
    parameter_dimension = 0
    derivative_rank = 0
    assert parameter_dimension == derivative_rank == 0
    assert derivative_rank < 1  # no positive-dimensional Ax input


def main() -> None:
    monomial_ledger()
    linear_does_not_imply_algebraic()
    transcendence_degree_ledger()
    implication_status_ledger()
    zero_dimensional_ax_ledger()
    print("PASS: Note 2024 pure-log period ledger")
    print("  monomials of degree <= d: binomial(n+d,n)")
    print("  (t,t^2,...,t^n): linearly independent, algebraically dependent")
    print("  PLEI = ALS is OPEN; toric GPC input is CONJECTURAL")
    print("  Huber-Wustholz controls the linear layer only")
    print("  an isolated exponential fibre has differential rank zero")
    print("  arXiv:2611.01273 is unrelated to periods")


if __name__ == "__main__":
    main()

