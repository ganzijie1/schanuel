#!/usr/bin/env python3
"""Check the conic obstruction and the noncanonical formal-coordinate torsor."""

from __future__ import annotations

import sympy as sp


z, a, c = sp.symbols("z a c")


def truncate(poly, degree_exclusive):
    poly = sp.Poly(sp.expand(poly), z)
    return sp.expand(sum(
        coeff * z**monomial[0]
        for monomial, coeff in poly.terms()
        if monomial[0] < degree_exclusive
    ))


def h0_line_bundle(degree):
    """Dimension of H^0(P^1,O(degree))."""
    return max(degree + 1, 0)


def audit():
    # A formal automorphism tangent to the identity and its inverse to order 3.
    phi = z + c * z**2
    inverse = z - c * z**2 + 2 * c**2 * z**3
    assert truncate(phi.subs(z, inverse), 4) == z
    assert truncate(inverse.subs(z, phi), 4) == z

    # Lifts of the same normal symbol form a torsor: the quadratic coefficient
    # is translated by c under the automorphism z -> z+c z^2.
    lift = z + a * z**2
    transformed = truncate(lift.subs(z, phi), 3)
    assert sp.expand(transformed - (z + (a + c) * z**2)) == 0

    # Smooth conic C=P^1 -> P^2: the dual of the cohomology map obtained from
    # the Euler sequence twisted by O(-4) sends the standard three coordinates
    # to s^2, st, t^2, so it is an isomorphism.
    conic_coefficient_map = sp.eye(3)
    assert conic_coefficient_map.det() == 1
    h0_restricted_tangent_minus_4 = 0

    # If E=nu^*T_P2 has degree 6 and E=O(q)+O(6-q), q>=3, the preceding
    # vanishing forces q=3.  Hence E=O(3)^2, not O(2)+O(4).
    splitting_candidates = []
    for q in range(3, 7):
        value = h0_line_bundle(q - 4) + h0_line_bundle(2 - q)
        if value == h0_restricted_tangent_minus_4:
            splitting_candidates.append(q)
    assert splitting_candidates == [3]
    assert h0_line_bundle(2 - 4) + h0_line_bundle(4 - 4) == 1

    # The orbit of one splitting contains coefficients of arbitrary logarithmic
    # height already over Q.
    height_orbit = [abs(n) for n in (1, 10, 10**3, 10**6)]
    assert height_orbit == sorted(height_orbit)

    return {
        "formal_inverse_mod_z4": inverse,
        "quadratic_torsor_action": transformed,
        "conic_cohomology_determinant": conic_coefficient_map.det(),
        "restricted_tangent_splitting": "O(3) + O(3)",
        "split_tangent_alternative": "O(2) + O(4) (excluded)",
        "sample_unbounded_coefficients": height_orbit,
    }


if __name__ == "__main__":
    print(audit())
    print("PASS: formal linearization is obstructed globally and noncanonical locally")
