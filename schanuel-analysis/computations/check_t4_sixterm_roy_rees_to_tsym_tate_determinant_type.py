#!/usr/bin/env python3
"""Check formal identities in the Roy/Rees-to-TSym determinant type audit."""

from fractions import Fraction
import sympy as sp


def check_tsym_determinant_character(max_h: int = 10) -> None:
    a, b = sp.symbols("a b", nonzero=True)
    c = sp.symbols("c", nonzero=True)

    for h in range(max_h + 1):
        H = h + 1
        e = h * H // 2
        m = 3 * e

        assert h * H % 2 == 0
        eigenvalues = [a ** (h - i) * b**i for i in range(H)]
        assert sp.prod(eigenvalues) == (a * b) ** e

        scalar_character = sp.prod([c**h for _ in range(H)])
        assert scalar_character == c ** (h * H)
        assert 2 * e == h * H

        # Q(m) has weight -2m; TSym^h of a weight -3 object has
        # determinant weight H*(-3h).
        assert -2 * m == -3 * h * H


def check_roy_polynomial_scaling(max_h: int = 10) -> None:
    c, g, q = sp.symbols("c g q", nonzero=True)

    for h in range(max_h + 1):
        H = h + 1
        factorial_cost = sp.prod(sp.factorial(j) for j in range(H))
        determinant = g * factorial_cost * q**H
        scaled = sp.expand(determinant.subs(q, c * q))
        assert sp.simplify(scaled / determinant) == c**H


def check_generator_ambiguity() -> None:
    V = sp.symbols("V", nonzero=True)

    # In Z[V,1/V], omega and V*omega generate the same rank-one module.
    generator_ratio = V
    assert generator_ratio.free_symbols == {V}
    assert not generator_ratio.is_Rational

    evaluated_ratio = generator_ratio.subs(V, sp.log(3))
    assert evaluated_ratio == sp.log(3)
    assert evaluated_ratio.is_rational is not True

    # The generic line is one-dimensional over Q(V), not over Q.  A finite
    # witness to the latter statement is the Q-linear independence of
    # 1,V,...,V^n in Q[V].
    for degree in range(1, 8):
        coefficients = sp.symbols(f"x0:{degree + 1}")
        polynomial = sum(coefficients[i] * V**i for i in range(degree + 1))
        equations = sp.Poly(polynomial, V).all_coeffs()
        solution = sp.solve(equations, coefficients, dict=True)
        assert solution == [{coefficient: 0 for coefficient in coefficients}]


def check_specialization_and_weight_no_go(max_h: int = 10) -> None:
    V = sp.symbols("V")
    polynomial = V + 1
    analytic_value = polynomial.subs(V, sp.log(3))
    algebraic_value = polynomial.subs(V, Fraction(2, 1))

    assert analytic_value == 1 + sp.log(3)
    assert algebraic_value == 3
    assert analytic_value != algebraic_value

    for h in range(1, max_h + 1):
        H = h + 1
        m = 3 * h * H // 2
        assert m > 0
        # Pure Hodge structures of different weights have no nonzero
        # morphism.  This checker fixes the relevant unequal weights.
        assert 0 != -2 * m


def main() -> None:
    check_tsym_determinant_character()
    check_roy_polynomial_scaling()
    check_generator_ambiguity()
    check_specialization_and_weight_no_go()
    print("PASS: Roy/Rees-to-TSym Tate determinant type identities verified")


if __name__ == "__main__":
    main()
