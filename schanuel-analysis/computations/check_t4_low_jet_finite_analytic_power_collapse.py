#!/usr/bin/env python3
"""Exact low-jet finite/analytic attachment and power-collapse checks."""

from __future__ import annotations

from math import comb, factorial
from pathlib import Path
import sys

import sympy as sp


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from check_t4_derivative_orbit_high_precision_theta_pairing import (
    exact_order_vector,
    precision_quotient,
)
from check_t4_derivative_topconormal_multiplicity import invariant_derivative_matrix
from check_t4_growing_level_top_smith_rankone import origin_matrix
from check_t4_to_postframe_gamma2_seven_layer_assembly import packet


X = sp.symbols("X")
ROOT = HERE.parent
REPORT = ROOT / "T4-LOW-JET-FINITE-ANALYTIC-POWER-COLLAPSE-AUDIT.md"


def hasse_translation(size: int, point: int) -> sp.Matrix:
    return sp.Matrix(
        size,
        size,
        lambda k, j: comb(j, k) * point ** (j - k) if k <= j else 0,
    )


def hasse_multiply_x_power(size: int, power: int, point: int) -> sp.Matrix:
    return sp.Matrix(
        size,
        size,
        lambda k, j: (
            comb(power, k - j) * point ** (power - k + j)
            if j <= k and k - j <= power
            else 0
        ),
    )


def valuation(value: int | sp.Integer, prime: int) -> int:
    value = abs(int(value))
    exponent = 0
    while value and value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def low_matrix(A: int, B: int, rank: int, nu: int):
    size = 2 * rank
    T = nu - size + 1
    precision = nu + 1
    seed = exact_order_vector(A, B, nu)
    derivative = invariant_derivative_matrix(A, B)
    orbit = [derivative**h * seed for h in range(size)]
    matrix = sp.zeros(size, size)

    for h, vector in enumerate(orbit):
        beta = precision_quotient(vector, A, B, T, rank, precision)
        clean = sp.Poly(
            sum(beta.coeff_monomial(X**j) * X**j for j in range(rank)), X
        )
        numerator = sp.Poly(beta.as_expr() - clean.as_expr(), X)
        tail, remainder = sp.div(numerator, sp.Poly(X**rank, X))
        assert remainder.is_zero
        chosen = tail if h < rank else clean
        row_offset = 0 if h < rank else rank
        for k in range(rank):
            matrix[row_offset + k, h] = chosen.coeff_monomial(X**k)

    origin = sp.Matrix(origin_matrix(A, B, nu + 1))
    leading_integer = int((origin[nu, :] * seed)[0])
    denominator = sp.prod(factorial(nu - rank - h) for h in range(size))
    assert matrix.det() == sp.Rational(leading_integer**size, denominator)
    assert matrix.det() * denominator == leading_integer**size
    return matrix, leading_integer, T, precision


def packet_check(A: int, B: int, rank: int, nu: int):
    matrix, leading_integer, T, precision = low_matrix(A, B, rank, nu)
    size = 2 * rank
    clearing = factorial(precision - 1)
    integral = (clearing * matrix).applyfunc(sp.cancel)
    assert all(value.q == 1 for value in integral)
    integral = integral.applyfunc(int)

    point = int(sp.nextprime(precision))
    while int(integral.det()) % point == 0:
        point = int(sp.nextprime(point))

    translation = sp.diag(
        hasse_translation(rank, point), hasse_translation(rank, point)
    )
    assert translation.det() == 1
    powers = sp.diag(
        hasse_multiply_x_power(rank, T, point),
        hasse_multiply_x_power(rank, T - rank, point),
    )
    finite_owner = powers * translation * integral
    expected_depth = rank * T + rank * (T - rank)
    assert valuation(finite_owner.det(), point) == expected_depth
    assert finite_owner.det() == point**expected_depth * integral.det()

    record = packet(5)
    l_sat = record["L_sat"]
    primitive = record["primitive"]
    ad = sp.eye(10)[:, 6]
    differential = sp.diag(*([l_sat] * size))
    source = sp.zeros(10 * size, size)
    target = sp.zeros(45 * size, size)
    for block in range(size):
        for column in range(size):
            value = finite_owner[block, column]
            source[10 * block : 10 * (block + 1), column] = 3 * value * ad
            target[45 * block : 45 * (block + 1), column] = value * primitive
    assert differential * source == target * (3 * sp.eye(size))

    return {
        "packet": (A, B, rank, nu),
        "prime": point,
        "leading_integer": leading_integer,
        "low_det": matrix.det(),
        "selected_prime_depth": expected_depth,
    }


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "EXACT LOW-JET DETERMINANT FORMULA:                   PROVED",
        "TRANSITION-NORMALIZED EXTERIOR:                      I^(2r)",
        "NEW GAIN BEYOND INDIVIDUAL CAUCHY INTEGRALITY:       FALSE",
        "NONORIGIN WRONSKIAN/T4 ROUTE RULED OUT:               FALSE",
        "SCHANUEL PROVED:                                     FALSE",
    ):
        assert token in text, token


def main() -> None:
    samples = ((3, 4, 3, 10), (4, 5, 4, 14), (2, 4, 2, 8))
    results = [packet_check(*sample) for sample in samples]
    report_contract()
    print(results)
    print("low-jet block anti-triangular determinant formula: PASS")
    print("selected-prime low-jet finite owner: PASS")
    print("actual repeated-T2-line attachment: PASS")
    print("TRANSITION_NORMALIZED_EXTERIOR=I^(2r)")
    print("LOW_JET_NEW_GAIN_BEYOND_CAUCHY_INTEGRALITY=FALSE")


if __name__ == "__main__":
    main()
