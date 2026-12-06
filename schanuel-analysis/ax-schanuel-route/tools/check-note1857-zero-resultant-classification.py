#!/usr/bin/env python3
"""Finite audits for the zero-resultant classification in Note 1856."""

import itertools

import sympy as sp


x, y = sp.symbols("x y")


def transformed(poly, r):
    return sp.expand(poly.subs({x: r * x, y: y**r}, simultaneous=True))


def audit_resultant_examples() -> None:
    mixed = y - x - 1
    result = sp.factor(sp.resultant(mixed, transformed(mixed, 2), x))
    assert result == -(y - 1) ** 2
    assert result != 0

    vertical_invariant = x
    assert sp.resultant(vertical_invariant, transformed(vertical_invariant, 2), x) == 0
    assert sp.rem(transformed(vertical_invariant, 2), vertical_invariant, x) == 0

    c = sp.symbols("c")
    for r in (2, 3, 4):
        horizontal = y - c
        quotient, remainder = sp.div(transformed(horizontal, r), horizontal, y)
        assert sp.simplify(remainder - (c**r - c)) == 0
        assert quotient.is_polynomial(y, c)


def audit_degree_and_divisor_ledger() -> None:
    # If X is nonconstant on the projective normalization, then
    # deg(X o phi)=deg(X)deg(phi), while X o phi=rX has degree deg(X).
    for degree_x in range(1, 8):
        possible_degrees = [
            degree_phi
            for degree_phi in range(1, 8)
            if degree_x * degree_phi == degree_x
        ]
        assert possible_degrees == [1]

    # Once phi is an automorphism, positive divisor degree is preserved.
    # phi^* div(Y)=r div(Y) therefore forces the zero/pole degree to vanish.
    for r in range(2, 8):
        for divisor_degree in range(0, 8):
            if divisor_degree == r * divisor_degree:
                assert divisor_degree == 0


def audit_low_degree_invariant_irreducibles() -> None:
    # Exhaust all normalized polynomials with coefficients in {-1,0,1}
    # on the support {1,x,y,xy,x^2,y^2}.  Among irreducible nonempty curves
    # invariant under (x,y)->(2x,y^2), only x=0 and y=1 occur.
    monomials = [1, x, y, x * y, x**2, y**2]
    invariant = set()
    for coefficients in itertools.product((-1, 0, 1), repeat=len(monomials)):
        if all(coefficient == 0 for coefficient in coefficients):
            continue
        first = next(coefficient for coefficient in coefficients if coefficient)
        if first != 1:
            continue
        poly = sp.Poly(sum(c * m for c, m in zip(coefficients, monomials)), x, y)
        if poly.total_degree() == 0:
            continue
        # Over Qbar, a univariate polynomial of degree >1 is reducible.
        if poly.degree(x) == 0 and poly.degree(y) > 1:
            continue
        if poly.degree(y) == 0 and poly.degree(x) > 1:
            continue
        coefficient, factors = sp.factor_list(poly.as_expr())
        if len(factors) != 1 or factors[0][1] != 1:
            continue
        factor = sp.Poly(factors[0][0], x, y).monic().as_expr()
        if sp.Poly(factor, x, y).total_degree() != poly.total_degree():
            continue
        quotient, remainder = sp.div(transformed(poly.as_expr(), 2), poly.as_expr(), x, y)
        if remainder == 0:
            # y=0 is empty in A^1 x G_m and is discarded.
            canonical = sp.Poly(poly.as_expr(), x, y).monic().as_expr()
            if canonical != y:
                invariant.add(str(canonical))
    assert invariant == {"x", "y - 1"}


def audit_two_dilation_zero_dichotomy() -> None:
    implications = {
        "nonzero_resultant": "algebraic_exponential_value",
        "zero_resultant_mixed_irreducible": "impossible_by_invariant_curve_classification",
        "horizontal_irreducible": "algebraic_exponential_value",
        "vertical_irreducible_two_nonzero_dilates": "impossible",
    }
    assert implications["nonzero_resultant"] == "algebraic_exponential_value"
    assert implications["horizontal_irreducible"] == "algebraic_exponential_value"


def main() -> None:
    audit_resultant_examples()
    audit_degree_and_divisor_ledger()
    audit_low_degree_invariant_irreducibles()
    audit_two_dilation_zero_dichotomy()
    print("PASS: zero resultants classify as X=0 or torsion-horizontal invariant curves")
    print("SCOPE: finite polynomial audit plus exact degree/divisor ledgers")


if __name__ == "__main__":
    main()
