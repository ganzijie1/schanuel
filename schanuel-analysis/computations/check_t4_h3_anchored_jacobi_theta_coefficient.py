"""Exact checks for the anchored Jacobi-theta endpoint reduction."""

from __future__ import annotations

from cmath import exp as cexp
from math import exp, floor, pi
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-ANCHORED-JACOBI-THETA-COEFFICIENT-REDUCTION.md"


def exact_endpoint_data(s: int) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix]:
    from check_t4_h3_allrank_schur_slope_small_s import jet_matrix
    from check_t4_h3_finite_height_crt_companion import (
        bezout_coefficients,
        local_cleared_certificate,
        primes_below,
    )

    a = sp.Matrix(jet_matrix(s))
    b = sp.Matrix([s**h for h in range(s * s // 2)])
    local = [local_cleared_certificate(s, p) for p in primes_below(s)]
    denominators = [item[1] for item in local]
    coefficients = bezout_coefficients(denominators)
    c0 = sp.Matrix(
        [
            sum(weight * item[2][index] for weight, item in zip(coefficients, local))
            for index in range(s * s)
        ]
    )
    assert a * c0 == -b
    return a, b, c0


def check_orthogonal_decomposition() -> None:
    for s in (3, 4):
        a, b, c0 = exact_endpoint_data(s)
        c_star = -a.T * (a * a.T).inv() * b
        projector = sp.eye(a.cols) - a.T * (a * a.T).inv() * a
        delta = projector * c0
        assert delta == c0 - c_star
        assert a * delta == sp.zeros(a.rows, 1)
        assert (c_star.T * delta)[0] == 0
        assert (c0.T * c0)[0] == (c_star.T * c_star)[0] + (delta.T * delta)[0]


def check_grade_one_theta_identity() -> None:
    # Toy endpoint system c1+c2=-1 with c0=(-1,0).
    a = sp.Matrix([[1, 1]])
    b = sp.Matrix([1])
    c0 = sp.Matrix([-1, 0])
    c_star = -a.T * (a * a.T).inv() * b
    delta = c0 - c_star
    kernel = sp.Matrix([1, -1])
    t = 0.7
    lhs = 0.0
    rhs = 0.0
    for q in range(-12, 13):
        c = c0 + q * kernel
        lhs += exp(-pi * t * (float((c.T * c)[0]) + 1.0))
        shifted = delta + q * kernel
        rhs += exp(-pi * t * float((shifted.T * shifted)[0]))
    rhs *= exp(-pi * t * (1.0 + float((c_star.T * c_star)[0])))
    assert abs(lhs - rhs) < 1e-14


def check_poisson_phase_toy() -> None:
    # Lambda=2Z, delta=1/3, det=2, dual=(1/2)Z.
    t = 0.9
    delta = 1.0 / 3.0
    primal = sum(exp(-pi * t * (delta + 2 * q) ** 2) for q in range(-30, 31))
    dual = sum(
        exp(-pi * (q / 2) ** 2 / t)
        * cexp(2j * pi * (q / 2) * delta)
        for q in range(-30, 31)
    ) / (2 * t**0.5)
    assert abs(primal - dual.real) < 1e-13
    assert abs(dual.imag) < 1e-13


def check_packing_tail_1d() -> None:
    # Any coset of Z has at most 2q+3 points in the ball of radius q+1.
    for delta in (0.0, 0.2, 0.49):
        for q in range(8):
            count = sum(
                abs(delta + z) < q + 1
                for z in range(-q - 3, q + 4)
            )
            assert count <= 2 * q + 3


def check_small_phase_ledger() -> None:
    from check_t4_h3_allrank_schur_slope_small_s import (
        enumerate_quadratic_ball,
        saturated_reduced_kernel,
    )

    expected = {
        3: sp.Rational(7, 33),
        4: sp.Rational(155687321, 27663334769),
    }
    for s, expected_distance in expected.items():
        a, b, c0 = exact_endpoint_data(s)
        projector = sp.eye(a.cols) - a.T * (a * a.T).inv() * a
        delta = projector * c0
        basis = saturated_reduced_kernel(s)
        gram = (basis * basis.T).inv()
        bound = min(gram[i, i] for i in range(gram.rows))
        vectors = enumerate_quadratic_ball(gram, bound)
        minimum = min(value for value, _ in vectors)
        coefficient = next(vector for value, vector in vectors if value == minimum)
        xi = (sp.Matrix([coefficient]) * gram * basis).T
        pairing = sp.factor((xi.T * delta)[0])
        fractional = pairing - sp.floor(pairing)
        distance = min(fractional, 1 - fractional)
        assert distance == expected_distance


def check_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "ENDPOINT_ORTHOGONAL_CVP_DECOMPOSITION:                PROVED",
        "ENDPOINT_ONE_EQUALS_FIRST_THETA_COEFFICIENT:           PROVED",
        "PHASED_DUAL_POISSON_FORMULA:                          PROVED",
        "PACKING_TAIL_CERTIFICATE_CRITERION:                    PROVED",
        "ABSOLUTE_DUAL_THETA_REDUCTION_VALID_HERE:              FALSE",
        "ANCHORED_THETA_SUBCRITICAL_RADIUS:                     OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    check_orthogonal_decomposition()
    check_grade_one_theta_identity()
    check_poisson_phase_toy()
    check_packing_tail_1d()
    check_small_phase_ledger()
    check_markers()
    print("T4_H3_ANCHORED_JACOBI_THETA_COEFFICIENT=PASS")
    print("ENDPOINT_GRADE=1")
    print("GLOBAL_IJCS_USED=False")
    print("ANCHORED_THETA_SUBCRITICAL_RADIUS=False")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
