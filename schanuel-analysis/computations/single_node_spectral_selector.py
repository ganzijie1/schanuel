"""Exact checks for the single-node spectral-selector identity."""

from math import factorial

import sympy as sp


Z, X = sp.symbols("Z X")


def apply_shift_polynomial(sequence, polynomial, base):
    poly = sp.Poly(polynomial, X)
    return sp.expand(
        sum(coefficient * sequence[base + degree]
            for (degree,), coefficient in poly.terms())
    )


def audit(additive_degree, polynomials, weight):
    top = max(index for index, polynomial in enumerate(polynomials) if polynomial != 0)
    degree = sp.degree(polynomials[top], Z)
    leading = sp.LC(sp.Poly(polynomials[top], Z))
    selector = (X - top) ** degree
    for color in range(1, top):
        selector *= (X - color) ** (additive_degree + 1)
    selector = sp.expand(selector)
    selector_degree = sp.degree(selector, X)
    base = additive_degree + 1

    def jet(order):
        value = 0
        for color, polynomial in enumerate(polynomials):
            term = polynomial
            for _ in range(order):
                term = sp.diff(term, Z) + color * term
            value += weight**color * term
        return sp.expand(value)

    sequence = {index: jet(index) for index in range(base + selector_degree + 1)}
    actual = apply_shift_polynomial(sequence, selector, base)
    expected = (
        weight**top
        * top**base
        * factorial(degree)
        * leading
        * factorial(top - 1) ** (additive_degree + 1)
    )
    coefficient_norm = sum(abs(int(value)) for value in sp.Poly(selector, X).all_coeffs())
    expected_norm = (
        (top + 1) ** degree
        * factorial(top) ** (additive_degree + 1)
    )
    assert sp.expand(actual - expected) == 0
    assert coefficient_norm == expected_norm
    result = {
        "A": additive_degree,
        "J": top,
        "d": degree,
        "selector_degree": selector_degree,
        "constant": expected,
        "coefficient_l1": coefficient_norm,
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    audit(3, [1 + Z, 2 - Z + Z**2, 3 + 2 * Z, 1 - Z + 2 * Z**3], 6)
    audit(4, [2 + Z**2, 1 - 3 * Z + Z**4, 2 + Z, 0], 5)
    audit(5, [1, 2 + Z**3, 0, 0, 0], 7)
