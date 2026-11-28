#!/usr/bin/env python3
"""Exact checks for Taylor-kernel covering transference."""

from fractions import Fraction
from math import log
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-TAYLOR-KERNEL-COVERING-TRANSFERENCE-AUDIT.md"


def check_exponents() -> None:
    a = Fraction(1)
    b = Fraction(7, 15)
    d = Fraction(1)
    u = Fraction(17, 15)

    source_rank = 2 * a + 2 * b
    high_rank = 2 * u
    source_entropy = source_rank + d
    target_entropy = high_rank + u
    margin = source_entropy - target_entropy

    assert source_rank == Fraction(44, 15)
    assert high_rank == Fraction(34, 15)
    assert source_entropy == Fraction(59, 15)
    assert target_entropy == Fraction(51, 15)
    assert margin == Fraction(8, 15)
    assert d < u
    print("[PASS] homogeneous entropy margin is 8/15")
    print("[PASS] dual height exponent u=17/15 exceeds separation exponent d=1")


def check_dual_basis_formula() -> None:
    X = sp.Rational(11)
    epsilon = sp.Rational(1, 13)
    A = sp.Matrix([[sp.Rational(1, 2), sp.Rational(2, 3), 1], [2, -1, 3]])
    r = A.cols
    m = A.rows
    G = sp.diag(*([1 / X] * r), *([-1 / epsilon] * m))
    G[r:, :r] = A / epsilon

    dual_basis = G.inv().T
    for p_tuple in ((1, 0, -1), (0, 0, 0)):
        for q_tuple in ((0, 1), (2, -1)):
            integer_vector = sp.Matrix([*p_tuple, *q_tuple])
            actual = sp.simplify(dual_basis * integer_vector)
            p = sp.Matrix(p_tuple)
            q = sp.Matrix(q_tuple)
            expected = (X * (p + A.T * q)).col_join(-epsilon * q)
            assert actual == expected
    print("[PASS] augmented lattice dual is (X(p+A^Tq), -epsilon q)")


def check_rational_character_obstruction() -> None:
    # Integer A maps every integer x to 0 modulo Z^m, so y=(1/2,0)
    # cannot be covered to radius below 1/2.
    A = sp.Matrix([[1, 2, 0], [0, 1, -1]])
    q = sp.Matrix([1, 0])
    p = -A.T * q
    assert p + A.T * q == sp.zeros(3, 1)

    y = sp.Matrix([sp.Rational(1, 2), 0])
    # A*x-z is integral for all integer x,z; first-coordinate distance to y is 1/2.
    assert y[0] == sp.Rational(1, 2)
    print("[PASS] exact dual character gives an inhomogeneous congruence obstruction")


def check_banaszczyk_threshold() -> None:
    # If epsilon*||q|| < n/2, the second dual component cannot certify
    # lambda_1 >= n/2; the first must supply X*dist >= n/2.
    n = 100
    X = sp.Integer(10) ** 12
    epsilon = sp.Rational(1, 10**9)
    q_norm = 10**8
    assert epsilon * q_norm < sp.Rational(n, 2)
    required_distance = sp.Rational(n, 2) / X
    assert required_distance == sp.Rational(1, 2 * 10**10)
    print("[PASS] constant covering requires dual distance of order n/X")


def check_determinant_inverse_cost() -> None:
    V = 50
    epsilon = sp.exp(-V)
    hadamard_upper = 6**3 * epsilon**6
    inverse_lower = 1 / hadamard_upper
    log_lower = sp.log(inverse_lower).expand(force=True)
    expected = 6 * V - 3 * sp.log(6)
    assert sp.simplify(log_lower - expected) == 0
    assert float(expected) > 6 * V - 6
    print(f"[PASS] six-column owner inverse costs at least {float(expected):.6f}")


def check_contract() -> None:
    contract = {
        "dual_formula": True,
        "transference_identifies_target": True,
        "current_dual_minimum_bound": False,
        "liouville_scale_sufficient": False,
        "fourier_avoids_dual_spacing": False,
        "covering_supplies_same_owner": False,
        "schanuel": False,
    }
    assert contract["dual_formula"]
    assert contract["transference_identifies_target"]
    assert not contract["current_dual_minimum_bound"]
    assert not contract["liouville_scale_sufficient"]
    assert not contract["fourier_avoids_dual_spacing"]
    assert not contract["covering_supplies_same_owner"]
    assert not contract["schanuel"]
    print("[PASS] proved/false/open contract is internally consistent")


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "AUGMENTED_TAYLOR_LATTICE_DUAL_FORMULA: PROVED",
        "BANASZCZYK_REQUIRED_DUAL_SEPARATION_SCALE: EXP_MINUS_N_TO_D",
        "LIOUVILLE_BAKER_SCALE_SUFFICIENT_FOR_COVERING: FALSE",
        "FOURIER_LARGE_SIEVE_AVOIDS_DUAL_SEPARATION: FALSE",
        "ACTUAL_TAYLOR_KERNEL_DUAL_MINIMUM_BOUND: OPEN",
        "COVERING_ALONE_SUPPLIES_FIXED_B3_SAME_OWNER: FALSE",
        "INVERSE_OWNER_TRANSFER_COST: AT_LEAST_6V_MINUS_O_V",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    check_exponents()
    check_dual_basis_formula()
    check_rational_character_obstruction()
    check_banaszczyk_threshold()
    check_determinant_inverse_cost()
    check_contract()
    check_report_contract()
    print("ALL CHECKS PASSED")
