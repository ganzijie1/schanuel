#!/usr/bin/env python3
"""Exact first-scale triangularization audit for Note 1917."""

import importlib.util
from math import comb, factorial
from pathlib import Path

import sympy as sp
from flint import fmpz_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "scan1912", HERE / "scan-catalan-e-pi-cleared-energy.py"
)
SCAN = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(SCAN)
CAUCHY = SCAN.CAUCHY


def check_endpoint_formulas():
    h = 2
    ders = SCAN.derangements(80)

    def g_moment(v):
        return sum(comb(h, ell) * ders[v + ell]
                   for ell in range(h + 1))

    def f_moment(v):
        return sum(comb(h, ell) * factorial(v + ell)
                   for ell in range(h + 1))

    c_parameter = 15
    facts = [factorial(j) for j in range(90)]
    for exponent in range(4):
        row = sp.Poly(
            sp.expand((1 - CAUCHY.t) ** h
                      * CAUCHY.t ** (c_parameter - 1 - exponent)),
            CAUCHY.t,
            domain=sp.ZZ,
        )
        for r in range(5):
            a_value = SCAN.endpoint_fast(
                row, r, True, facts, ders
            )
            assert a_value == (
                (-1) ** (r + c_parameter - 1 - exponent)
                * g_moment(r + c_parameter - 1 - exponent)
            )
            if r:
                b_value = SCAN.endpoint_fast(
                    row, r - 1, False, facts, ders
                )
                assert b_value == (
                    (-1) ** (r + c_parameter - 2 - exponent)
                    * f_moment(r + c_parameter - 2 - exponent)
                )


def check_first_scale_determinant():
    n, g, h = 48, 4, 2
    length, c_parameter = 59, 63
    p_count = n - g
    p_rows, d_rows = CAUCHY.catalan_rows(
        n, g, h, c_parameter
    )
    max_degree = max(
        max(row.degree() for row in p_rows),
        max(row.degree() for row in d_rows if not row.is_zero),
    )
    facts = [factorial(j) for j in range(max_degree + length + 2)]
    ders = SCAN.derangements(max_degree + length + 2)

    original = []
    for degree in range(p_count):
        row = p_rows[g + degree]
        original.append([
            SCAN.endpoint_fast(row, r, True, facts, ders)
            for r in range(length + 1)
        ])
    for degree in range(1, g + 1):
        row = d_rows[g + degree]
        original.append(
            [0] + [
                SCAN.endpoint_fast(row, r - 1, False, facts, ders)
                for r in range(1, length + 1)
            ]
        )

    monomial = []
    for exponent in range(p_count):
        row = sp.Poly(
            sp.expand((1 - CAUCHY.t) ** h
                      * CAUCHY.t ** (c_parameter - 1 - exponent)),
            CAUCHY.t,
            domain=sp.ZZ,
        )
        monomial.append([
            SCAN.endpoint_fast(row, r, True, facts, ders)
            for r in range(length + 1)
        ])
    for exponent in range(g):
        row = sp.Poly(
            sp.expand((1 - CAUCHY.t) ** h
                      * CAUCHY.t ** (c_parameter - 1 - exponent)),
            CAUCHY.t,
            domain=sp.ZZ,
        )
        monomial.append(
            [0] + [
                SCAN.endpoint_fast(row, r - 1, False, facts, ders)
                for r in range(1, length + 1)
            ]
        )

    original_det = fmpz_mat([
        row[:n] for row in original
    ]).det()
    monomial_det = fmpz_mat([
        row[:n] for row in monomial
    ]).det()
    exponent = comb(p_count - 1, 2) + comb(g, 2)
    assert monomial_det != 0
    assert original_det == (2 ** exponent) * monomial_det
    assert exponent == 909


if __name__ == "__main__":
    check_endpoint_formulas()
    check_first_scale_determinant()
    print("Note 1917 extreme-channel triangularization: PASS")
