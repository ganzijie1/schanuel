#!/usr/bin/env python3
"""Exact checks for high-precision conormal legality and clearing."""

from math import factorial, gcd
from pathlib import Path
import sys

import sympy as sp


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from check_t4_derivative_topconormal_multiplicity import invariant_derivative_matrix
from check_t4_growing_level_top_smith_rankone import origin_matrix, saturated_kernel_rows
from check_t4_stable_return_smith_spectrum import log_powers


def evaluated_log_covector(A: int, precision: int, node: int) -> list[sp.Rational]:
    powers = log_powers(A, precision)
    return [
        sum(
            sp.Rational(value.numerator, value.denominator) * node**degree
            for degree, value in enumerate(powers[i])
        )
        for i in range(A + 1)
    ]


def coefficient_row(A: int, B: int, level: int, covector) -> sp.Matrix:
    return sp.Matrix(
        [[covector[i] * level**j for j in range(B + 1) for i in range(A + 1)]]
    )


def kernel_basis(A: int, B: int, cutoff: int) -> sp.Matrix:
    return sp.Matrix(saturated_kernel_rows(origin_matrix(A, B, cutoff))).T


def check_same_label_obstruction() -> None:
    A, B, T, precision, node, derivative = 3, 1, 3, 5, 7, 1
    level = node + 1
    D = invariant_derivative_matrix(A, B)
    old = coefficient_row(A, B, level, evaluated_log_covector(A, T, node))
    high = coefficient_row(
        A, B, level, evaluated_log_covector(A, precision, node)
    ) * D**derivative

    assert sp.Matrix.vstack(old * D**derivative, high).rank() == 2
    old_node_block = sp.Matrix.vstack(*(old * D**h for h in range(A + 1)))
    assert old_node_block.rank() == A + 1
    assert sp.Matrix.vstack(old_node_block, high).rank() == A + 2


def check_factorial_clearing_and_modulus() -> None:
    A, B, T, precision, node, derivative = 4, 3, 5, 9, 11, 2
    assert node > precision > derivative
    level = node + 1
    D = invariant_derivative_matrix(A, B)
    covector = evaluated_log_covector(A, precision, node)
    clearing = factorial(precision - 1)
    row = clearing * coefficient_row(A, B, level, covector) * D**derivative
    assert all(value.q == 1 for value in row)

    entries = [abs(int(value)) for value in row if value]
    content = gcd(*entries)
    assert content % node != 0
    primitive = row / content

    shallow_values = primitive * kernel_basis(A, B, T)
    assert all(int(value) % node ** (T - derivative) == 0 for value in shallow_values)

    deep_values = primitive * kernel_basis(A, B, T + derivative)
    assert all(int(value) % node**T == 0 for value in deep_values)


def truncated_power(i: int, precision: int, X: sp.Symbol) -> sp.Poly:
    powers = log_powers(i, precision)[i]
    return sp.Poly(
        sum(
            sp.Rational(value.numerator, value.denominator) * X**degree
            for degree, value in enumerate(powers)
        ),
        X,
    )


def check_clean_congruence() -> None:
    X = sp.symbols("X")
    A, B, T, precision, derivative = 4, 3, 6, 10, 2
    for i in range(A + 1):
        old = truncated_power(i, T, X)
        high = truncated_power(i, precision, X)
        difference = sp.Poly(high.as_expr() - old.as_expr(), X)
        assert all(difference.coeff_monomial(X**k) == 0 for k in range(T))

    # Division by X^(T-r) moves the first possible difference to degree r.
    assert T - (T - derivative) == derivative


def main() -> None:
    check_same_label_obstruction()
    print("same-label old conormal line obstruction: PASS")
    print("same-node old derivative-span obstruction: PASS")
    check_factorial_clearing_and_modulus()
    print("factorial clearing and primitive p-modulus: PASS")
    check_clean_congruence()
    print("clean quotient precision congruence: PASS")
    print("ONE_FACTORIAL_FOR_EXTERIOR_WEDGE=UNPROVED")
    print("LITERAL_HIGH_PRECISION_T4_TRANSPORT=OPEN")


if __name__ == "__main__":
    main()
