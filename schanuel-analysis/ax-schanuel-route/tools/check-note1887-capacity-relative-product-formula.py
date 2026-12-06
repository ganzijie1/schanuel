#!/usr/bin/env python3
"""Finite exact ledgers for Note 1887; no capacity packet is constructed."""

from fractions import Fraction
from math import comb

import sympy as sp


T, Z = sp.symbols("T Z")


def translated_coefficients(coefficients: list[int], center: int) -> list[int]:
    polynomial = sum(value*T**index for index, value in enumerate(coefficients))
    return [int(value) for value in
            reversed(sp.Poly(sp.expand(polynomial.subs(T, Z+center)), Z).all_coeffs())]


def recover_from_translated(translated: list[int], center: int) -> list[int]:
    polynomial = sum(value*Z**index for index, value in enumerate(translated))
    return [int(value) for value in
            reversed(sp.Poly(sp.expand(polynomial.subs(Z, T-center)), T).all_coeffs())]


def check_disk_coefficient_extraction() -> None:
    for degree in range(1, 9):
        coefficients = [(-1)**k * (2*k+1) for k in range(degree+1)]
        for center in (-2, -1, 0, 1, 3):
            translated = translated_coefficients(coefficients, center)
            assert recover_from_translated(translated, center) == coefficients
            translated_max = max(abs(value) for value in translated)
            # If translated coefficients are bounded by C rho^{-j}, then
            # original coefficients are bounded by C(1+|c|)^delta rho^{-delta}.
            rho = Fraction(1, 3)
            cauchy_constant = max(Fraction(abs(value))*rho**j
                                  for j, value in enumerate(translated))
            bound = cauchy_constant * (1+abs(center))**degree / rho**degree
            assert max(abs(value) for value in coefficients) <= bound
            assert translated_max <= sum(abs(value)*(1+abs(center))**degree
                                         for value in coefficients)


def check_product_formula_example() -> None:
    # For K=Q(sqrt(2)), norm of a+b sqrt(2) is the product of two embeddings.
    for a in range(-8, 9):
        for b in range(-8, 9):
            if a == b == 0:
                continue
            norm = a*a - 2*b*b
            assert norm != 0
            assert abs(norm) >= 1


def check_one_point_cancellation() -> None:
    for delta in (1, 2, 5, 20, 100):
        for selected_gain in (1, 10, 100):
            derivative_height = 3
            other_height = 2
            radius_cost = delta * (selected_gain + derivative_height)
            required = radius_cost + other_height
            assert required >= selected_gain
            assert not (selected_gain > required)


def check_jet_critical_ratio() -> None:
    for delta in range(1, 30):
        for m in range(delta):
            assert Fraction(delta, m+1) >= 1
        assert Fraction(delta, delta+1) < 1


def check_scale_comparison() -> None:
    for r in (10, 30, 100, 300):
        degree = r
        delta = r*degree
        coefficient_height = r*r
        fixed_capacity_cost = coefficient_height + delta
        algebraic_specialization_cost = delta*coefficient_height
        assert fixed_capacity_cost == 2*r*r
        assert algebraic_specialization_cost == r**4
        shrinking_log_radius = r*r
        assert delta*shrinking_log_radius == r**4


def check_normal_form_dimension() -> None:
    for r in range(2, 9):
        for degree in range(r, 3*r):
            standard = [(i, j) for i in range(r)
                        for j in range(degree-i+1)]
            expected = comb(degree+2, 2)-comb(degree-r+2, 2)
            assert len(standard) == expected


def main() -> None:
    check_disk_coefficient_extraction()
    check_product_formula_example()
    check_one_point_cancellation()
    check_jet_critical_ratio()
    check_scale_comparison()
    check_normal_form_dimension()
    print("Note 1887 capacity/relative-product-formula ledgers: PASS")


if __name__ == "__main__":
    main()
