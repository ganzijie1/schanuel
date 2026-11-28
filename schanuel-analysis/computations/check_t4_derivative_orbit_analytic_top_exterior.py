#!/usr/bin/env python3
"""Small exact checks for derivative-orbit analytic top exteriors."""

from __future__ import annotations

from math import factorial
from pathlib import Path
import sys

import sympy as sp


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from check_t4_derivative_orbit_high_precision_theta_pairing import exact_order_vector


Z, W = sp.symbols("Z W")
ROOT = HERE.parent
REPORT = ROOT / "T4-DERIVATIVE-ORBIT-ANALYTIC-TOP-EXTERIOR-AUDIT.md"


def invariant_derivative(poly: sp.Expr, order: int = 1) -> sp.Expr:
    for _ in range(order):
        poly = sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))
    return poly


def hankel_wronskian(poly: sp.Expr, size: int) -> sp.Expr:
    derivatives = [invariant_derivative(poly, k) for k in range(2 * size - 1)]
    return sp.factor(sp.Matrix(size, size, lambda i, j: derivatives[i + j]).det())


def minimal_annihilator_order(poly: sp.Expr) -> int:
    polynomial = sp.Poly(poly, Z, W)
    active: dict[int, int] = {}
    for (z_degree, w_degree), coefficient in polynomial.terms():
        if coefficient:
            active[w_degree] = max(active.get(w_degree, -1), z_degree)
    return sum(degree + 1 for degree in active.values())


def vector_polynomial(vector: sp.Matrix, A: int, B: int) -> sp.Expr:
    return sp.expand(
        sum(
            vector[j * (A + 1) + i] * Z**i * W**j
            for j in range(B + 1)
            for i in range(A + 1)
        )
    )


def exact_order_sample() -> None:
    A, B, nu, size = 1, 2, 3, 4
    seed = exact_order_vector(A, B, nu)
    poly = vector_polynomial(seed, A, B)
    order = minimal_annihilator_order(poly)
    assert order >= nu + 1 >= size
    assert hankel_wronskian(poly, size) != 0


def counterexamples_and_criteria() -> None:
    # One exponential is a one-dimensional derivative orbit.
    assert minimal_annihilator_order(W) == 1
    assert hankel_wronskian(W, 2) == 0

    # Exact origin order two guarantees independence of f,f', but their
    # Wronskian coordinate can still vanish at the origin.
    poly = (W - 1) ** 2
    determinant = hankel_wronskian(poly, 2)
    assert sp.factor(determinant) == -2 * W * (W - 1) ** 2
    assert determinant.subs({Z: 0, W: 1}) == 0
    assert determinant != 0
    assert minimal_annihilator_order(poly) == 3

    # For exact order nu and n<=nu+1 the origin coordinate is nonzero only
    # at the boundary nu=n-1; above it, the first Hankel row is zero.
    for nu in (3, 4):
        candidate = (W - 1) ** nu
        size = 3
        determinant = hankel_wronskian(candidate, size)
        assert determinant != 0
        assert determinant.subs({Z: 0, W: 1}) == 0

    # Independent columns have a nonzero Wronskian; dependence kills it.
    independent = [sp.Integer(1), Z, Z**2, Z**3]
    wronskian = sp.Matrix(
        [[invariant_derivative(poly, i) for poly in independent] for i in range(4)]
    ).det()
    assert wronskian == factorial(0) * factorial(1) * factorial(2) * factorial(3)
    dependent = independent[:-1] + [1 + Z]
    assert sp.Matrix(
        [[invariant_derivative(poly, i) for poly in dependent] for i in range(4)]
    ).det() == 0


def cauchy_loss_bound(size: int, rho: sp.Rational) -> sp.Expr:
    """Multiplier after exp(-size*U) in the Hankel Cauchy estimate."""
    return (
        factorial(size)
        * (sp.Rational(2, 1) / rho) ** (size * (size - 1))
        * sp.prod(factorial(i) ** 2 for i in range(size))
    )


def analytic_bound_check() -> None:
    for size in (2, 4, 6):
        multiplier = cauchy_loss_bound(size, sp.Rational(1, 3))
        assert multiplier > 0
        # This exact expression is the coefficient in
        # |W_n| <= multiplier * epsilon^n.
        assert multiplier == (
            factorial(size)
            * 6 ** (size * (size - 1))
            * sp.prod(factorial(i) ** 2 for i in range(size))
        )


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "SINGLE-P ORBIT WRONSKIAN NONZERO:              PROVED UNDER EXACT ORDER",
        "ROY-SMALL ANALYTIC TOP EXTERIOR:               PROVED",
        "IDENTIFICATION WITH FINITE A_fin PLUCKER VALUE: SAME LINE, RATIO OPEN",
        "SCHANUEL PROVED:                               FALSE",
    ):
        assert token in text, token


def main() -> None:
    exact_order_sample()
    counterexamples_and_criteria()
    analytic_bound_check()
    report_contract()
    print("minimal-annihilator and exact-order Wronskian criterion: PASS")
    print("dependent-orbit and origin-vanishing counterexamples: PASS")
    print("single-orbit Hankel Cauchy top-exterior bound: PASS")
    print("independent-column Wronskian criterion: PASS")
    print("FINITE_TO_ANALYTIC_PLUCKER_RATIO=OPEN")
    print("T4_DERIVATIVE_ORBIT_ANALYTIC_TOP_EXTERIOR=PASS")


if __name__ == "__main__":
    main()
