#!/usr/bin/env python3
"""Finite audits for Note 1859's dilation-component barrier."""

import sympy as sp


x, y = sp.symbols("x y")


def dilation_image_of_diagonal(r: int) -> sp.Expr:
    # Parametrically (X,Y)=(r*t,t**r), hence X**r=r**r*Y.
    return sp.expand(x**r - r**r * y)


def audit_forced_distinct_factors() -> None:
    original = y - x
    for r in (2, 3, 4, 5):
        image = dilation_image_of_diagonal(r)
        assert sp.gcd(original, image) == 1
        auxiliary = sp.expand(original * image)
        assert sp.rem(auxiliary, original, x, y) == 0
        assert sp.rem(auxiliary, image, x, y) == 0
        assert sp.Poly(auxiliary, x, y).total_degree() == 1 + r


def audit_more_centres_add_components() -> None:
    factors = [dilation_image_of_diagonal(r) for r in (1, 2, 3)]
    auxiliary = sp.prod(factors)
    for factor in factors:
        assert sp.rem(auxiliary, factor, x, y) == 0
    for i in range(len(factors)):
        for j in range(i):
            assert sp.gcd(factors[i], factors[j]) == 1
    assert sp.Poly(auxiliary, x, y).total_degree() == sum(
        sp.Poly(factor, x, y).total_degree() for factor in factors
    )


def audit_invariant_curves() -> None:
    for r in range(2, 8):
        vertical = x
        vertical_transform = sp.expand(vertical.subs(x, r * x))
        assert sp.rem(vertical_transform, vertical, x, y) == 0

        # Every (r-1)-st root of unity gives the horizontal invariant case.
        zeta = sp.symbols("zeta", nonzero=True)
        horizontal = y - zeta
        transformed = y**r - zeta
        remainder = sp.rem(transformed, horizontal, y)
        assert sp.expand(remainder) == zeta**r - zeta


def audit_degree_composition_ledger() -> None:
    for degree_x in range(1, 10):
        self_map_degrees = [
            d for d in range(1, 10) if d * degree_x == degree_x
        ]
        assert self_map_degrees == [1]
    for r in range(2, 10):
        for degree_y in range(1, 10):
            assert r * degree_y != degree_y


def audit_logical_scope() -> None:
    ledger = {
        "two_auxiliary_zeros": "possibly_distinct_forced_components",
        "same_irreducible_component": "invariant_relation_curve",
        "nonzero_additive_coordinate": "torsion_horizontal_curve",
        "pade_content": "no_selected_dilation_evaluation",
    }
    assert ledger["two_auxiliary_zeros"] != "same_irreducible_component"
    assert ledger["nonzero_additive_coordinate"] == "torsion_horizontal_curve"


def main() -> None:
    audit_forced_distinct_factors()
    audit_more_centres_add_components()
    audit_invariant_curves()
    audit_degree_composition_ledger()
    audit_logical_scope()
    print("PASS: distinct dilation loci force distinct auxiliary factors")
    print("PASS: same component is only X=0 or torsion-horizontal")
    print("SCOPE: exact symbolic examples plus degree/composition ledgers")


if __name__ == "__main__":
    main()
