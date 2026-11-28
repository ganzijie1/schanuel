#!/usr/bin/env python3
"""Exact finite orbit-to-repeated-T2-line attachment and obstruction audit."""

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
from check_t4_high_precision_conormal_legality_and_clearing import (
    coefficient_row,
    evaluated_log_covector,
)
from check_t4_to_postframe_gamma2_seven_layer_assembly import packet


X = sp.symbols("X")
ROOT = HERE.parent
REPORT = ROOT / "T4-HIGH-PRECISION-ORBIT-TO-REPEATED-T2-LINES-AUDIT.md"


def hasse_value(poly: sp.Poly, order: int, point: int) -> sp.Rational:
    return sp.Rational(sp.diff(poly.as_expr(), X, order).subs(X, point), factorial(order))


def hasse_translation(size: int, point: int) -> sp.Matrix:
    return sp.Matrix(
        size,
        size,
        lambda k, j: comb(j, k) * point ** (j - k) if k <= j else 0,
    )


def hasse_multiply_x_power(size: int, power: int, point: int) -> sp.Matrix:
    """Jet matrix for f -> X^power f at X=point."""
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


def actual_two_channel_matrix(A: int, B: int, rank: int, nu: int, point: int):
    """Return the literal clean/tail Hasse rows on the full derivative orbit."""
    T = nu - 2 * rank + 1
    precision = nu + 1
    seed = exact_order_vector(A, B, nu)
    derivative = invariant_derivative_matrix(A, B)
    orbit = [derivative**h * seed for h in range(2 * rank)]

    clean_parts = []
    tail_parts = []
    for vector in orbit:
        beta = precision_quotient(vector, A, B, T, rank, precision)
        clean = sp.Poly(sum(beta.coeff_monomial(X**j) * X**j for j in range(rank)), X)
        numerator = sp.Poly(beta.as_expr() - clean.as_expr(), X)
        tail, remainder = sp.div(numerator, sp.Poly(X**rank, X))
        assert remainder.is_zero
        clean_parts.append(clean)
        tail_parts.append(tail)

    # Rows are (boundary Hasse order, clean Hasse order), each for 0<=k<r.
    boundary = sp.Matrix(
        [[hasse_value(poly, k, point) for poly in tail_parts] for k in range(rank)]
    )
    clean = sp.Matrix(
        [[hasse_value(poly, k, point) for poly in clean_parts] for k in range(rank)]
    )
    paired = boundary.col_join(clean)
    return paired, boundary, clean, precision


def packet_check(A: int, B: int, rank: int, nu: int):
    T = nu - 2 * rank + 1
    point = int(sp.nextprime(nu + 1))
    while True:
        paired, boundary, clean, precision = actual_two_channel_matrix(
            A, B, rank, nu, point
        )
        clearing = factorial(precision - 1)
        integral_candidate = (clearing * paired).applyfunc(sp.cancel)
        if (
            paired.det() != 0
            and all(value.q == 1 for value in integral_candidate)
            and int(integral_candidate.det()) % point != 0
        ):
            break
        point = int(sp.nextprime(point))

    # The first r orbit columns are deep, so their clean channel is zero.
    assert clean[:, :rank] == sp.zeros(rank, rank)
    assert boundary[:, :rank].det() != 0
    assert clean[:, rank:].det() != 0

    integral = (clearing * paired).applyfunc(sp.cancel)
    assert all(value.q == 1 for value in integral)
    integral = integral.applyfunc(int)
    assert integral.det() != 0

    # Restore the powers removed by the clean/deep quotient coordinates.
    deep_power = hasse_multiply_x_power(rank, T, point)
    clean_power = hasse_multiply_x_power(rank, T - rank, point)
    assert deep_power.det() == point ** (rank * T)
    assert clean_power.det() == point ** (rank * (T - rank))
    finite_owner = sp.diag(deep_power, clean_power) * integral
    expected_depth = rank * T + rank * (T - rank)
    assert valuation(finite_owner.det(), point) == expected_depth

    # A literal repeated actual-T2-line square exists for every integral A.
    record = packet(5)
    l_sat = record["L_sat"]
    primitive = record["primitive"]
    ad = sp.eye(10)[:, 6]
    assert l_sat * ad == primitive
    size = 2 * rank
    source = sp.zeros(10 * size, size)
    target = sp.zeros(45 * size, size)
    for block in range(size):
        for column in range(size):
            value = integral[block, column]
            source[10 * block : 10 * (block + 1), column] = 3 * value * ad
            target[45 * block : 45 * (block + 1), column] = value * primitive
    differential = sp.diag(*([l_sat] * size))
    assert differential * source == target * (3 * sp.eye(size))

    # The same actual repeated-line square accepts the finite-owner matrix.
    finite_source = sp.zeros(10 * size, size)
    finite_target = sp.zeros(45 * size, size)
    for block in range(size):
        for column in range(size):
            value = finite_owner[block, column]
            finite_source[10 * block : 10 * (block + 1), column] = 3 * value * ad
            finite_target[45 * block : 45 * (block + 1), column] = value * primitive
    assert differential * finite_source == finite_target * (3 * sp.eye(size))
    # Primitivity guarantees a coordinate which is a unit at the selected prime.
    pivot = next(i for i, value in enumerate(primitive) if int(value) % point != 0)
    pivot_minor = finite_target.extract(
        [45 * block + pivot for block in range(size)], range(size)
    )
    assert valuation(pivot_minor.det(), point) == expected_depth

    # The old U_p endpoint can absorb this matrix only through an indexed
    # lattice change.  It is not the claimed based/unimodular identification.
    translation = hasse_translation(size, point)
    change = hasse_translation(size, -point) * integral
    assert translation * change == integral
    assert abs(int(change.det())) != 1

    gram = integral.T * integral
    old = gram[:rank, :rank]
    cross = gram[:rank, rank:]
    halo = gram[rank:, rank:]
    schur = sp.simplify(halo - cross.T * old.inv() * cross)
    assert sp.factor(schur.det() * old.det()) == integral.det() ** 2

    return {
        "parameters": (A, B, rank, nu, point),
        "det_integral_paired": int(integral.det()),
        "unimodular_change": False,
        "schur_numerator_identity": True,
        "selected_prime_depth": expected_depth,
    }


def old_t4_span_obstruction() -> None:
    A, B, T, precision, node, derivative_order = 3, 1, 3, 5, 7, 1
    D = invariant_derivative_matrix(A, B)
    old_covector = evaluated_log_covector(A, T, node)
    high_covector = evaluated_log_covector(A, precision, node)
    old = coefficient_row(A, B, node + 1, old_covector)
    high = coefficient_row(A, B, node + 1, high_covector) * D**derivative_order
    old_block = sp.Matrix.vstack(*(old * D**h for h in range(A + 1)))
    assert sp.Matrix.vstack(old_block, high).rank() == old_block.rank() + 1


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "FINITE FULL-COEFFICIENT-FIBRE ATTACHMENT:          CONSTRUCTED",
        "IDENTIFICATION WITH U_p AS A BASED LATTICE MAP:    FALSE IN SAMPLES",
        "LITERAL OLD T4 CONORMAL CHAIN LIFT:                OPEN",
        "SELECTED-PRIME FINITE OWNER ON REPEATED LINES:     CONSTRUCTED",
        "ROY-SMALL ANALYTIC OWNER FOR THAT SAME MATRIX:     OPEN",
        "SCHANUEL PROVED:                                   FALSE",
    ):
        assert token in text, token


def main() -> None:
    results = [
        packet_check(3, 4, 3, 10),
        packet_check(2, 4, 2, 8),
    ]
    old_t4_span_obstruction()
    report_contract()
    print(results)
    print("literal two-channel orbit matrix and integral clearing: PASS")
    print("finite repeated actual-T2-line commuting square: PASS")
    print("selected-prime finite owner on the same repeated lines: PASS")
    print("U_p factorization requires a non-unimodular lattice change: PASS")
    print("same-node old T4 conormal-span obstruction: PASS")
    print("GENERAL_LITERAL_T4_CHAIN_LIFT=OPEN")
    print("ROY_SMALL_ANALYTIC_OWNER_FOR_SAME_MATRIX=OPEN")
    print("HIGH_PRECISION_ORBIT_TO_REPEATED_T2_LINES=PARTIAL")


if __name__ == "__main__":
    main()
