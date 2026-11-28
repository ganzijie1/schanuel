"""Exact denominators for multiplicity-two spectral Hermite projectors."""

from math import factorial, lcm

import sympy as sp


T = sp.symbols("T")


def projectors(max_color: int):
    degree = 2 * (max_color + 1) - 1
    coefficients = sp.symbols(f"c0:{degree + 1}")
    generic = sum(coefficients[index] * T**index for index in range(degree + 1))
    result = []
    for color in range(max_color + 1):
        for derivative in (0, 1):
            equations = []
            for node in range(max_color + 1):
                equations.append(
                    generic.subs(T, node) - int(node == color and derivative == 0)
                )
                equations.append(
                    sp.diff(generic, T).subs(T, node)
                    - int(node == color and derivative == 1)
                )
            solution = sp.solve(equations, coefficients, dict=True)[0]
            result.append(sp.Poly(sp.expand(generic.subs(solution)), T))
    return result


def audit(max_color: int):
    family = projectors(max_color)
    denominator = 1
    for polynomial in family:
        denominator = lcm(
            denominator,
            *(int(sp.denom(value)) for value in polynomial.all_coeffs()),
        )
    harmonic_denominator = 1
    for value in range(1, max_color + 1):
        harmonic_denominator = lcm(harmonic_denominator, value)
    bound = factorial(max_color) ** 2 * harmonic_denominator
    assert bound % denominator == 0
    result = {
        "B": max_color,
        "maximum_degree": max(polynomial.degree() for polynomial in family),
        "common_denominator": denominator,
        "uniform_denominator_bound": bound,
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    for spectral_degree in range(1, 9):
        audit(spectral_degree)
