"""Hermite projectors from invariant D-jets to binary-color ordinary jets."""

from math import factorial, lcm

import sympy as sp


T, X = sp.symbols("T X")


def projector(additive_degree: int, color: int, derivative: int) -> sp.Poly:
    degree = 2 * additive_degree + 1
    coefficients = sp.symbols(f"c0:{degree + 1}")
    polynomial = sum(coefficients[index] * T**index for index in range(degree + 1))
    equations = []
    for spectral_node in (0, 1):
        for order in range(additive_degree + 1):
            target = int(spectral_node == color and order == derivative)
            equations.append(
                sp.diff(polynomial, T, order).subs(T, spectral_node)
                - target * factorial(order)
            )
    solution = sp.solve(equations, coefficients, dict=True)[0]
    return sp.Poly(sp.expand(polynomial.subs(solution)), T)


def audit(additive_degree: int) -> dict[str, int]:
    denominator = 1
    maximum_degree = 0
    for color in (0, 1):
        for derivative in range(additive_degree + 1):
            polynomial = projector(additive_degree, color, derivative)
            maximum_degree = max(maximum_degree, polynomial.degree())
            denominator = lcm(
                denominator,
                *(int(sp.denom(value)) for value in polynomial.all_coeffs()),
            )
            for spectral_node in (0, 1):
                expansion = sp.Poly(
                    sp.rem(polynomial.as_expr().subs(T, spectral_node + X), X ** (additive_degree + 1), X),
                    X,
                )
                expected = X**derivative if spectral_node == color else 0
                assert sp.expand(expansion.as_expr() - expected) == 0
    return {
        "additive_degree": additive_degree,
        "maximum_D_order": maximum_degree,
        "common_monomial_denominator": denominator,
    }


if __name__ == "__main__":
    for degree in range(1, 9):
        print(audit(degree), flush=True)
