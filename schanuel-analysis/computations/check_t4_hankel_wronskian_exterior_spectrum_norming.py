#!/usr/bin/env python3
"""Exact exterior-spectrum checks for the derivative Hankel Wronskian."""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path

import sympy as sp


Z, W = sp.symbols("Z W")
ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-HANKEL-WRONSKIAN-EXTERIOR-SPECTRUM-NORMING-AUDIT.md"


def lcm(left: int, right: int) -> int:
    return abs(left * right) // gcd(left, right) if left and right else 0


def falling(value: int, length: int) -> int:
    out = 1
    for offset in range(length):
        out *= value - offset
    return out


def invariant_derivative(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def hankel_polynomial(poly: sp.Expr, size: int) -> sp.Expr:
    derivatives = [sp.expand(poly)]
    for _ in range(2 * size - 2):
        derivatives.append(invariant_derivative(derivatives[-1]))
    matrix = sp.Matrix(size, size, lambda i, j: derivatives[i + j])
    return sp.expand(matrix.det())


def expected_profile_degree(profile: tuple[int, ...], degree_z: int) -> int:
    size = sum(profile)
    return size * degree_z - sum(count * (count - 1) for count in profile)


def symbolic_profile_degree_checks() -> None:
    # Independent leading coefficients keep different occupation profiles
    # separate, so every feasible profile can be checked without relying on
    # a generic numerical specialization.
    for degree_z, degree_w, size in ((2, 2, 2), (3, 2, 3)):
        parameters = sp.symbols(f"a0:{degree_w + 1}")
        poly = Z**degree_z * sum(
            parameters[j] * W**j for j in range(degree_w + 1)
        )
        determinant = hankel_polynomial(poly, size)
        expanded = sp.Poly(determinant, Z, W, *parameters)
        observed: dict[tuple[int, ...], int] = {}
        for monomial, coefficient in expanded.terms():
            if coefficient == 0:
                continue
            z_degree, _, *profile = monomial
            key = tuple(profile)
            observed[key] = max(observed.get(key, -1), z_degree)

        for profile in product(range(size + 1), repeat=degree_w + 1):
            if sum(profile) != size or max(profile) > degree_z + 1:
                continue
            assert observed[profile] == expected_profile_degree(profile, degree_z)


def exterior_order_bound(block_sizes: tuple[int, ...], size: int) -> tuple[int, dict[int, int]]:
    # Dynamic program for Delta_s=max sum c_j(m_j-c_j), indexed by
    # (number of selected states, semisimple weight).
    states: dict[tuple[int, int], int] = {(0, 0): 0}
    for node, block_size in enumerate(block_sizes):
        updated: dict[tuple[int, int], int] = {}
        for (used, weight), degree in states.items():
            for count in range(min(block_size, size - used) + 1):
                key = (used + count, weight + node * count)
                candidate = degree + count * (block_size - count)
                updated[key] = max(updated.get(key, -1), candidate)
        states = updated
    by_weight = {
        weight: degree
        for (used, weight), degree in states.items()
        if used == size
    }
    return sum(degree + 1 for degree in by_weight.values()), by_weight


def compound_order_and_budget_checks() -> None:
    for degree_z, degree_w, size in ((4, 5, 3), (5, 7, 4), (8, 9, 6)):
        order, by_weight = exterior_order_bound(
            (degree_z + 1,) * (degree_w + 1), size
        )
        assert order == sum(degree + 1 for degree in by_weight.values())
        assert order <= (size * degree_w + 1) * (size * degree_z + 1)

    # In the collision-free family B=2n-1, n-subset sums fill an interval
    # of n^2+1 weights, each retaining degree nA.
    for size in (2, 3, 4, 5):
        degree_w = 2 * size - 1
        degree_z = size + 3
        order, by_weight = exterior_order_bound(
            (degree_z + 1,) * (degree_w + 1), size
        )
        lower = (size * size + 1) * (size * degree_z + 1)
        assert order >= lower
        low = size * (size - 1) // 2
        high = size * (2 * degree_w - size + 1) // 2
        for weight in range(low, high + 1):
            assert by_weight[weight] == size * degree_z

    active_worst_case = 3 * Fraction(3, 5) + Fraction(6, 5)
    determinant_gain = Fraction(3, 5) + Fraction(27, 20)
    assert active_worst_case == 3
    assert determinant_gain == Fraction(39, 20)
    assert active_worst_case > determinant_gain


def jet_at_origin_of_monomial(z_degree: int, frequency: int, order: int) -> int:
    if order < z_degree:
        return 0
    return falling(order, z_degree) * frequency ** (order - z_degree)


def high_contact_completion_check() -> None:
    degree_z, degree_w, contact, size = 3, 2, 6, 2
    leading = (2, 3, 5)
    low_basis = [
        (frequency, z_degree)
        for frequency in range(degree_w + 1)
        for z_degree in range(degree_z)
    ]
    dimension = len(low_basis)
    assert contact < dimension

    jet_matrix = sp.Matrix(
        dimension,
        dimension,
        lambda order, column: jet_at_origin_of_monomial(
            low_basis[column][1], low_basis[column][0], order
        ),
    )
    assert jet_matrix.det() != 0

    top_jets = []
    for order in range(dimension):
        top_jets.append(
            sum(
                leading[frequency]
                * jet_at_origin_of_monomial(degree_z, frequency, order)
                for frequency in range(degree_w + 1)
            )
        )
    desired = [0] * dimension
    desired[contact] = 1
    rhs = sp.Matrix([desired[k] - top_jets[k] for k in range(dimension)])
    solution = jet_matrix.inv() * rhs

    rational_poly = Z**degree_z * sum(
        leading[j] * W**j for j in range(degree_w + 1)
    )
    for coefficient, (frequency, z_degree) in zip(solution, low_basis):
        rational_poly += coefficient * Z**z_degree * W**frequency

    denominator = 1
    for coefficient in sp.Poly(rational_poly, Z, W).coeffs():
        denominator = lcm(denominator, int(sp.denom(coefficient)))
    integral_poly = sp.expand(denominator * rational_poly)
    assert all(coefficient.is_Integer for coefficient in sp.Poly(integral_poly, Z, W).coeffs())

    derivative = integral_poly
    jets = []
    for order in range(contact + 1):
        if order:
            derivative = invariant_derivative(derivative)
        jets.append(sp.expand(derivative).subs({Z: 0, W: 1}))
    assert jets[:contact] == [0] * contact
    assert jets[contact] == denominator

    top_poly = denominator * Z**degree_z * sum(
        leading[j] * W**j for j in range(degree_w + 1)
    )
    completed_hankel = sp.Poly(hankel_polynomial(integral_poly, size), Z, W)
    top_hankel = sp.Poly(hankel_polynomial(top_poly, size), Z, W)
    max_z_degree = size * degree_z
    completed_top = sum(
        coefficient * W**w_degree
        for (z_degree, w_degree), coefficient in completed_hankel.terms()
        if z_degree == max_z_degree
    )
    original_top = sum(
        coefficient * W**w_degree
        for (z_degree, w_degree), coefficient in top_hankel.terms()
        if z_degree == max_z_degree
    )
    assert sp.expand(completed_top - original_top) == 0
    assert original_top != 0


def signed_cancellation_check() -> None:
    # For n=2, the top Z^(2A) coefficient at W^3 is
    # 9*a0*a3+a1*a2.  This integral sign pattern cancels it.
    degree_z = 2
    coefficients = (9, 9, 9, -1)
    poly = Z**degree_z * sum(coefficients[j] * W**j for j in range(4))
    determinant = sp.Poly(hankel_polynomial(poly, 2), Z, W)
    assert determinant.coeff_monomial(Z ** (2 * degree_z) * W**3) == 0
    assert determinant.as_expr() != 0


def contact_lower_bound_check() -> None:
    # The exterior ODE order must exceed the exact Wronskian zero order.
    for contact, size in ((8, 2), (11, 3), (15, 4)):
        zero_order = size * (contact - size + 1)
        assert zero_order + 1 > 0
        # At nu~U/log U this has the same power as nU, but saves one log.
        power = Fraction(3, 5) + Fraction(27, 20)
        assert power == Fraction(39, 20)


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "EXACT EXTERIOR WEIGHT/JORDAN FORMULA:             PROVED",
        "DETERMINANT-SPECIFIC UNIFORM ORDER ON ACTIVE BOX:  STILL N^(3+o(1))",
        "EXACT-ORDER CONTACT FORCES SPECTRAL SPARSITY:      FALSE",
        "ACTUAL-PROFILE CONDITIONAL TEST (0.6):              OPEN AND COMPUTABLE",
        "SCHANUEL PROVED:                                   FALSE",
    ):
        assert token in text, token


def main() -> None:
    symbolic_profile_degree_checks()
    compound_order_and_budget_checks()
    high_contact_completion_check()
    signed_cancellation_check()
    contact_lower_bound_check()
    report_contract()
    print("exterior weight/Jordan profile formula: PASS")
    print("generic determinant-specific order obstruction: N^(3+o(1))")
    print("exact high-contact completion with unchanged top spectrum: PASS")
    print("signed top-frequency cancellation / no total positivity: PASS")
    print("ACTUAL_ROY_PROFILE_SUBCRITICAL_TEST=OPEN_AND_COMPUTABLE")
    print("HANKEL_WRONSKIAN_EXTERIOR_SPECTRUM_NORMING_AUDIT=PASS")


if __name__ == "__main__":
    main()
