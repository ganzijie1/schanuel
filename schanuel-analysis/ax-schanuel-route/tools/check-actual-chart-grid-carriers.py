#!/usr/bin/env python3
"""Check the literal spectral-grid carriers of actual Hermite relations.

For a row functional lambda, Note 86 associates, for each rectangle pair
(i,j), a bivariate spectral polynomial F_(i,j)(u,v).  A lower-chart
P(D_z)^h relation should be divisible by the single grid factor P(v); its
reflected upper-chart copy should be divisible by P(u).  (The power h is
same-chart Weyl depth, not grid-intersection order.)  After simultaneously swapping
(i,j,u,v), the two quotients must agree.  This is the concrete carrier
identification needed before the abstract grid Koszul sign can be attached.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from math import comb, factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


LAYER = load("check-all-layerwise-chart-chains.py", "actual_layers")
COUPLING = load("check-multilayer-coupling-chains.py", "actual_couplings")
BASE = LAYER.BASE

Polynomial = dict[tuple[int, int], Fraction]


def add_term(poly: Polynomial, monomial: tuple[int, int], value: Fraction):
    if not value:
        return
    new_value = poly.get(monomial, Fraction()) + value
    if new_value:
        poly[monomial] = new_value
    elif monomial in poly:
        del poly[monomial]


def spectral_polynomial(relation, i: int, j: int, a_value: int = 1) -> Polynomial:
    """Return F_(e,d)(u,v) from Note 86, equation (1.3)."""
    e = i - j
    d = i + j
    result: Polynomial = {}
    for (q, n), row_value in relation.items():
        for ell in range(min(d, q) + 1):
            total = q - ell
            difference = n - e
            if (total + difference) % 2:
                continue
            p = (total + difference) // 2
            r = total - p
            if p < 0 or r < 0:
                continue
            coefficient = (
                row_value
                * comb(d, ell)
                * Fraction(a_value**r, factorial(p) * factorial(r))
            )
            add_term(result, (p, r), coefficient)
    return result


def multiply_univariate(poly: Polynomial, factor: list[int], variable: int) -> Polynomial:
    result: Polynomial = {}
    for (pu, pv), value in poly.items():
        for degree, coefficient in enumerate(factor):
            if coefficient:
                exponents = (pu + degree, pv) if variable == 0 else (pu, pv + degree)
                add_term(result, exponents, value * coefficient)
    return result


def divide_monic_univariate(poly: Polynomial, divisor: list[int], variable: int):
    """Exact long division by a monic polynomial in u (0) or v (1)."""
    remainder = dict(poly)
    quotient: Polynomial = {}
    degree = len(divisor) - 1
    assert divisor[-1] == 1
    while remainder:
        candidates = [monomial for monomial in remainder if monomial[variable] >= degree]
        if not candidates:
            break
        lead = max(candidates, key=lambda monomial: (monomial[variable], monomial[1-variable]))
        coefficient = remainder[lead]
        quotient_monomial = list(lead)
        quotient_monomial[variable] -= degree
        quotient_monomial = tuple(quotient_monomial)
        add_term(quotient, quotient_monomial, coefficient)
        for power, divisor_coefficient in enumerate(divisor):
            if not divisor_coefficient:
                continue
            monomial = list(quotient_monomial)
            monomial[variable] += power
            add_term(remainder, tuple(monomial), -coefficient * divisor_coefficient)
    return quotient, remainder


def swap_variables(poly: Polynomial) -> Polynomial:
    return {(v, u): value for (u, v), value in poly.items()}


def carrier_check(L: int, kind: str, h: int, q: int):
    B = 2 * L + 1
    P = BASE.annihilator_coefficients(B)
    divisor = P
    if kind == "layer":
        lower = LAYER.layer_relation(L, h, q)
    else:
        lower = COUPLING.coupling_relation(L, h, q)
    upper = BASE.reflect(lower)

    nonzero_carriers = 0
    for i in range(L + 1):
        for j in range(L + 1):
            lower_spectral = spectral_polynomial(lower, i, j)
            upper_reflected_spectral = spectral_polynomial(upper, j, i)
            lower_carrier, lower_remainder = divide_monic_univariate(
                lower_spectral, divisor, variable=1
            )
            upper_carrier, upper_remainder = divide_monic_univariate(
                upper_reflected_spectral, divisor, variable=0
            )
            assert not lower_remainder, (L, kind, h, q, i, j, "lower", lower_remainder)
            assert not upper_remainder, (L, kind, h, q, i, j, "upper", upper_remainder)
            # rho sends (i,j,u,v) to (j,i,v,u).  After removing the chart
            # annihilator, this is a literal equality of carrier polynomials.
            assert lower_carrier == swap_variables(upper_carrier), (
                L,
                kind,
                h,
                q,
                i,
                j,
                lower_carrier,
                upper_carrier,
            )
            assert multiply_univariate(lower_carrier, divisor, 1) == lower_spectral
            if lower_carrier:
                nonzero_carriers += 1
    return {
        "L": L,
        "B": B,
        "kind": kind,
        "h": h,
        "q": q,
        "grid_annihilator_power": 1,
        "nonzero_rectangle_carriers": nonzero_carriers,
    }


if __name__ == "__main__":
    cases = []
    for L in (1, 2, 3):
        cases.extend(
            [
                (L, "layer", 0, 0),
                (L, "layer", 2, 0),
                (L, "coupling", 3, 0),
                (L, "coupling", 4, 0),
                (L, "coupling", 4, 1),
            ]
        )
    for case in cases:
        print(carrier_check(*case))
    print(
        "PASS over Q: actual lower/upper Hermite relations have reflected "
        "single-P(v)/P(u) spectral carriers"
    )
