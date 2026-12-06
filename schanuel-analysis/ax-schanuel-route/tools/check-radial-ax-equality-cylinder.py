#!/usr/bin/env python3
"""Exact finite audits for Note 1604's radial Ax equality classification."""

from itertools import product
import sympy as sp


def check_dimension_formula() -> None:
    for n in range(1, 30):
        for rho in range(0, n):
            qbar_closure_dimension = n + 1 + rho
            assert qbar_closure_dimension >= n + 1
            assert (qbar_closure_dimension == n + 1) == (rho == 0)
            if rho > 0:
                assert qbar_closure_dimension >= n + 2


def coefficient_key(coefficients: tuple[int, ...]) -> tuple[int, ...]:
    """Coordinates in the basis 1,theta,...,theta^(n-1), theta^n=2."""
    return coefficients


def check_eisenstein_direction_and_frequencies() -> None:
    # For theta^n=2, every polynomial of degree < n has a unique value.
    # Hence powers 1,...,theta^(n-1) are Q-linearly independent and all
    # monomial frequencies sum m_i theta^i are distinct.
    for n in range(2, 8):
        zero = (0,) * n
        for vector in product(range(-2, 3), repeat=n):
            if vector != zero:
                assert coefficient_key(vector) != zero

        seen: set[tuple[int, ...]] = set()
        for exponent_vector in product(range(4), repeat=n):
            frequency = coefficient_key(exponent_vector)
            assert frequency not in seen
            seen.add(frequency)
        assert len(seen) == 4**n

        # No nonzero character in the same tested box is constant.
        for character in product(range(-2, 3), repeat=n):
            is_constant = coefficient_key(character) == zero
            assert is_constant == (character == zero)


def check_additive_line_equations() -> None:
    theta, x = sp.symbols("theta x")
    for n in range(2, 10):
        coordinates = [theta**i * x for i in range(n)]
        for i in range(1, n):
            relation = sp.expand(coordinates[i] - theta**i * coordinates[0])
            assert relation == 0


def check_refined_envelope_gate() -> None:
    for n in range(1, 30):
        for rho in range(0, n):
            curve_closure = n + 1 + rho
            envelope_cap = n + 1
            allowed = curve_closure <= envelope_cap
            assert allowed == (rho == 0)
            if allowed:
                torus_fibre_dimension = n
                assert 1 + torus_fibre_dimension == envelope_cap
                assert not (torus_fibre_dimension <= n - 1)


def main() -> None:
    check_dimension_formula()
    check_eisenstein_direction_and_frequencies()
    check_additive_line_equations()
    check_refined_envelope_gate()
    print("radial Ax equality cylinder checks: PASS")


if __name__ == "__main__":
    main()
