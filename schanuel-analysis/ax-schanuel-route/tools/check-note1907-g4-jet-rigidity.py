#!/usr/bin/env python3
"""Exact finite checks for Note 1907's fixed-jet and Chow ledgers."""

from __future__ import annotations

import math

import sympy as sp


def confluent_jet_matrix(frequencies: list[int], degree: int) -> sp.Matrix:
    size = len(frequencies) * (degree + 1)
    rows = []
    for derivative in range(size):
        row = []
        for lam in frequencies:
            for power in range(degree + 1):
                if derivative < power:
                    row.append(0)
                else:
                    row.append(
                        math.factorial(derivative)
                        // math.factorial(derivative - power)
                        * lam ** (derivative - power)
                    )
        rows.append(row)
    return sp.Matrix(rows)


def check_fixed_jet_threshold() -> None:
    for frequencies, degree in [([0, 1], 2), ([-2, 1, 4], 1), ([1, 3, 7], 3)]:
        matrix = confluent_jet_matrix(frequencies, degree)
        assert matrix.rows == len(frequencies) * (degree + 1)
        assert matrix.det() != 0


def check_polynomial_exponential_independence() -> None:
    # Restrictions of monomials x^i y^j to (t,e^t) are t^i e^(jt).
    for total_degree in range(1, 6):
        columns: list[tuple[int, int]] = []
        for j in range(total_degree + 1):
            for i in range(total_degree - j + 1):
                columns.append((j, i))
        size = len(columns)
        rows = []
        for derivative in range(size):
            row = []
            for frequency, power in columns:
                if derivative < power:
                    row.append(0)
                else:
                    row.append(
                        math.factorial(derivative)
                        // math.factorial(derivative - power)
                        * frequency ** (derivative - power)
                    )
            rows.append(row)
        assert sp.Matrix(rows).det() != 0


def check_taylor_contact_without_fixed_degree() -> None:
    z = sp.symbols("z")
    for order in range(1, 10):
        truncation = sum(z**k / sp.factorial(k) for k in range(order + 1))
        # The first omitted exponential coefficient is nonzero at order N+1.
        assert sp.diff(sp.exp(z) - truncation, z, order + 1).subs(z, 0) == 1
        for jet in range(order + 1):
            assert sp.diff(sp.exp(z) - truncation, z, jet).subs(z, 0) == 0
        assert sp.Poly(truncation, z).degree() == order


def check_chow_dimension_threshold() -> None:
    # Universal cycle dimension (n-1)+Chow dimension versus orbit n+rho.
    for n in range(2, 9):
        chow_dimension = 1
        envelope_dimension = (n - 1) + chow_dimension
        for rho in range(0, n):
            orbit_lower_bound = n + rho
            fits = orbit_lower_bound <= envelope_dimension
            assert fits == (rho == 0)


def main() -> None:
    check_fixed_jet_threshold()
    check_polynomial_exponential_independence()
    check_taylor_contact_without_fixed_degree()
    check_chow_dimension_threshold()
    print("Note 1907 G4 jet-rigidity checks: PASS")


if __name__ == "__main__":
    main()

