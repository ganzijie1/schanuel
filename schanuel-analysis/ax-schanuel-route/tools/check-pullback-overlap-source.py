#!/usr/bin/env python3
"""Check the source-level overlap block for the exact pullback Q_T.

The important point is that a reflected upper carrier is tau(G), not G in
the global coordinates of Q_T.  Hence a reflected pair is a literal Koszul
overlap only when its two carrier families agree.  The universal constrained
overlap b_H=(-P_v H,P_u H), however, always belongs to Q_T and gives a
strict source-to-pullback chain square.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


C = load("check-actual-chart-grid-carriers.py", "overlap_carriers")


def add_poly(left, right, right_scale=Fraction(1)):
    out = dict(left)
    for monomial, value in right.items():
        C.add_term(out, monomial, right_scale * value)
    return out


def scale_poly(poly, scalar):
    return {monomial: scalar * value for monomial, value in poly.items() if scalar * value}


def zero_family(L):
    return {(i, j): {} for i in range(L + 1) for j in range(L + 1)}


def add_family(left, right, right_scale=Fraction(1)):
    return {
        key: add_poly(left[key], right[key], right_scale)
        for key in left
    }


def scale_family(family, scalar):
    return {key: scale_poly(value, scalar) for key, value in family.items()}


def multiply_family(family, P, variable):
    return {
        key: C.multiply_univariate(value, P, variable)
        for key, value in family.items()
    }


def tau_family(family, L):
    return {
        (i, j): C.swap_variables(family[(j, i)])
        for i in range(L + 1)
        for j in range(L + 1)
    }


def tau_pair(pair, L):
    A, lower = pair
    return tau_family(lower, L), tau_family(A, L)


def d1(pair, P):
    A, lower = pair
    return add_family(
        multiply_family(A, P, 0),
        multiply_family(lower, P, 1),
    )


def d2(H, P):
    return (
        scale_family(multiply_family(H, P, 1), -1),
        multiply_family(H, P, 0),
    )


def carrier_families(L, kind, h, q):
    P = C.BASE.annihilator_coefficients(2 * L + 1)
    if kind == "layer":
        lower_row = C.LAYER.layer_relation(L, h, q)
    else:
        lower_row = C.COUPLING.coupling_relation(L, h, q)
    upper_row = C.BASE.reflect(lower_row)

    lower = zero_family(L)
    upper = zero_family(L)
    for i in range(L + 1):
        for j in range(L + 1):
            lower_spectral = C.spectral_polynomial(lower_row, i, j)
            upper_spectral = C.spectral_polynomial(upper_row, i, j)
            lower[(i, j)], remainder = C.divide_monic_univariate(
                lower_spectral, P, variable=1
            )
            assert not remainder
            upper[(i, j)], remainder = C.divide_monic_univariate(
                upper_spectral, P, variable=0
            )
            assert not remainder
    assert upper == tau_family(lower, L)
    return P, lower, upper


def check_case(L, kind, h, q):
    P, G, upper = carrier_families(L, kind, h, q)
    zero = zero_family(L)

    # Universal constrained source block:
    #   Omega_H -> b_H,  kappa_1(Omega_H)=H, kappa_0(b_H)=d_2(H).
    boundary = d2(G, P)
    assert d1(boundary, P) == zero
    assert boundary == d2(G, P)  # literal chain-map square

    # Reflection on oriented degree two is H |-> -tau(H).
    reflected_boundary = tau_pair(boundary, L)
    reflected_top = scale_family(tau_family(G, L), -1)
    assert reflected_boundary == d2(reflected_top, P)
    assert scale_family(tau_family(reflected_top, L), -1) == G

    # Existing pure chart lifts are (upper,0) and (0,lower).  The tempting
    # boundary made from a reflected pair uses tau(G) in its first component.
    # It equals d_2(G) iff the global carrier is tau-invariant.
    naive = (
        scale_family(multiply_family(upper, P, 1), -1),
        multiply_family(G, P, 0),
    )
    is_common = upper == G
    assert (naive == boundary) == is_common
    expected_d1 = multiply_family(add_family(G, upper, -1), P, 0)
    expected_d1 = multiply_family(expected_d1, P, 1)
    assert d1(naive, P) == expected_d1

    # In the genuine carrier fiber product g^+(x^+)=g^-(x^-)=H, the
    # source formula -P_v x^+ + P_u x^- maps exactly to d_2(H).
    common_upper = G
    fiber_boundary = (
        scale_family(multiply_family(common_upper, P, 1), -1),
        multiply_family(G, P, 0),
    )
    assert fiber_boundary == boundary
    return is_common


if __name__ == "__main__":
    cases = []
    for L in (1, 2, 3):
        cases.extend(
            [
                (L, "layer", 0, 0),
                (L, "layer", 1, 0),
                (L, "layer", 2, 0),
                (L, "coupling", 3, 0),
                (L, "coupling", 4, 0),
                (L, "coupling", 4, 1),
            ]
        )
    invariant = sum(check_case(*case) for case in cases)
    print(
        "PASS over Q: 18 actual reflected carrier families, universal "
        "source overlaps, d1*d2=0, and oriented reflection all agree; "
        f"{invariant} reflected cases are literal common-carrier fiber overlaps"
    )
