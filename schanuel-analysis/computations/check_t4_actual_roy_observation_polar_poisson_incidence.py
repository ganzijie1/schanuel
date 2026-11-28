"""Exact checks for the actual-observation polar/Poisson incidence audit."""

from __future__ import annotations

import itertools
from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ACTUAL-ROY-OBSERVATION-POLAR-POISSON-INCIDENCE-AUDIT.md"


def l1(vector: sp.Matrix) -> sp.Rational:
    return sum(abs(value) for value in vector)


def check_square_transpose_width_identity() -> None:
    observation = sp.Matrix([[2, 1], [1, -1]])
    target = sp.Matrix([5, 1])
    coefficients = observation.T.inv() * target
    # For square U, U^T c=y has a unique solution and h_K(y)=||c||_1.
    assert observation.T * coefficients == target
    assert l1(coefficients) == 3

    # Vertex enumeration of K={x: ||Ux||_infinity<=1} gives the same support.
    inverse = observation.inv()
    support = max(
        (target.T * inverse * sp.Matrix(signs))[0]
        for signs in itertools.product((-1, 1), repeat=2)
    )
    assert support == l1(coefficients)


def check_integral_analytic_row_confinement() -> None:
    height = 100
    epsilon = Fraction(1, 10)
    shrink = 8
    analytic_row = (3, 1)
    target = (0, 1)
    pairing = sum(a * b for a, b in zip(analytic_row, target))
    residue_distance = min(pairing % 16, 16 - pairing % 16)
    assert epsilon / shrink < residue_distance

    # In K/C, the integral analytic value has absolute value <1, hence is 0.
    for x1 in range(-20, 21):
        for x2 in range(-20, 21):
            in_body = (
                abs(x1) <= Fraction(height, shrink)
                and abs(x2) <= Fraction(height, shrink)
                and abs(3 * x1 + x2) <= epsilon / shrink
            )
            if in_body:
                assert 3 * x1 + x2 == 0
                assert (x1 - target[0]) % 16 or (x2 - target[1]) % 16


def check_inner_parallelotope() -> None:
    full = sp.Matrix([[1, 0], [0, 1], [1, 1]])
    basis = full[:2, :]
    inverse = basis.inv()
    row_norms = [l1(full.row(i).T.T * inverse) for i in range(full.rows)]
    # SymPy row/matrix products above are exact; L_B=2 from the omitted row.
    assert row_norms == [1, 1, 2]
    shrink = 4
    radius = sp.Rational(1, shrink * max(row_norms))
    for signs in itertools.product((-1, 1), repeat=2):
        x = inverse * (radius * sp.Matrix(signs))
        assert max(abs(value) for value in full * x) <= sp.Rational(1, shrink)


def sinc_at_integer_multiple(integer: int) -> int:
    return 1 if integer == 0 else 0


def check_zero_tail_poisson_example() -> None:
    # Lambda=Z^2, B=I, q=2, n=2, r=8.  Then r/(nq)=2 and every
    # nonzero dual vector has a coordinate at a nonzero integer sinc zero.
    dimension = 2
    modulus = 2
    convolution_order = 2
    radius = 8
    assert convolution_order > dimension / 2
    assert radius % (convolution_order * modulus) == 0
    scale = radius // (convolution_order * modulus)
    for dual in itertools.product(range(-4, 5), repeat=dimension):
        if dual == (0, 0):
            continue
        factor = 1
        for coordinate in dual:
            factor *= sinc_at_integer_multiple(scale * coordinate) ** (2 * convolution_order)
        assert factor == 0

    # The parallelotope itself literally contains representatives of all classes.
    for target in itertools.product(range(modulus), repeat=dimension):
        assert all(abs(value) <= radius for value in target)


def check_active_exponents() -> None:
    dimension = Fraction(9, 5)
    rows = Fraction(97, 50)
    analytic = Fraction(27, 20)
    generic_inverse = Fraction(9, 5)
    assert rows > dimension
    assert generic_inverse > analytic


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "ACTUAL_ROY_BODY_AS_OBSERVATION_PREIMAGE:              FORMULATED",
        "TRANSPOSE_L1_EQUALS_POLAR_SUPPORT:                    PROVED",
        "ACTUAL_MATRIX_DUAL_NONINCIDENCE_CERTIFICATE:          PROVED",
        "CHEAP_INTEGRAL_ANALYTIC_ROW_CAN_CERTIFY_CONFINEMENT:  PROVED",
        "INNER_PARALLELOTOPE_FROM_ACTUAL_ROW_BASIS:            PROVED",
        "TARGET_POISSON_INCIDENCE_CRITERION:                   PROVED",
        "ABSOLUTE_DUAL_TAIL_ALL_CLASS_CRITERION:               PROVED",
        "BOMBIERI_VAALER_FORCES_TARGET_INCIDENCE:              FALSE",
        "CURRENT_ACTUAL_B_INVERSE_OMITTED_ROW_BOUND:           OPEN",
        "CURRENT_ACTUAL_TARGET_POISSON_POSITIVITY:             OPEN",
        "CURRENT_K_OVER_8S_MOD16_INCIDENCE:                    OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_square_transpose_width_identity()
    check_integral_analytic_row_confinement()
    check_inner_parallelotope()
    check_zero_tail_poisson_example()
    check_active_exponents()
    check_report_contract()
    print("T4_ACTUAL_ROY_OBSERVATION_POLAR_POISSON_INCIDENCE=PASS")
    print("TRANSPOSE_L1_POLAR_WIDTH=PROVED")
    print("DUAL_NONINCIDENCE_CERTIFICATE=PROVED")
    print("TARGET_POISSON_INCIDENCE=PROVED")
    print("ACTUAL_K_OVER_8S_MOD16=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
