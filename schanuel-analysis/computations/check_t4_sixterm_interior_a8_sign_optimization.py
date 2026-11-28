"""Exact A=8 and vertex-sign optimization for the interior six-term family."""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import factorial, log, sqrt
from pathlib import Path
import sys

import mpmath as mp
import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import check_t4_sixterm_interior_tempered_gauss_manin as original  # noqa: E402


CUTOFF = 200
FACTORIALS = [factorial(n) for n in range(CUTOFF + 1)]
SIGNS = tuple(product((-1, 1), repeat=2))


def ct_hessian(A: int, alpha: int, epsilon: int, b: int = 3):
    """Exact order-CUTOFF Hessian and a common entrywise tail bound."""
    h = [Fraction(0), Fraction(0), Fraction(0)]
    for n in range(1, CUTOFF + 1):
        moments = [0, 0, 0]
        for k in range(n // 7 + 1):
            remainder = n - 7 * k
            if remainder % 2:
                continue
            j = remainder // 2
            multiplicity = FACTORIALS[n] // (
                FACTORIALS[k] ** 3
                * FACTORIALS[j + 4 * k]
                * FACTORIALS[j]
            )
            term = multiplicity * alpha**k * (epsilon * b) ** j
            moments[0] += term
            moments[1] += j * term
            moments[2] += j * j * term
        alternating = 1 if n % 2 else -1
        h[0] += Fraction(alternating * n * moments[0], A**n)
        h[1] += Fraction(-alternating * moments[1], A**n)
        h[2] += Fraction(alternating * moments[2], n * A**n)

    radius = Fraction(7, A)
    tail = radius ** (CUTOFF + 1) * Fraction(
        (CUTOFF + 1) - CUTOFF * radius, (1 - radius) ** 2
    )
    return tuple(h), tail


def det_interval(h, error: Fraction):
    h11, h12, h22 = h
    determinant = h11 * h22 - h12 * h12
    determinant_error = error * (
        abs(h11) + abs(h22) + 2 * abs(h12)
    ) + 2 * error * error
    return determinant - determinant_error, determinant + determinant_error


def classify(h, error: Fraction) -> str:
    lower, upper = det_interval(h, error)
    if min(h[0], h[2]) - error > 0 and lower > 0:
        return "SPD"
    if max(h[0], h[2]) + error < 0 and lower > 0:
        return "NEGATIVE_DEFINITE"
    if upper < 0:
        return "INDEFINITE"
    raise AssertionError("interval does not classify Hessian")


def labelled_numerics(h):
    mp.mp.dps = 60
    matrix = mp.matrix([
        [mp.mpf(h[0].numerator) / h[0].denominator,
         mp.mpf(h[1].numerator) / h[1].denominator],
        [mp.mpf(h[1].numerator) / h[1].denominator,
         mp.mpf(h[2].numerator) / h[2].denominator],
    ])
    labels = mp.diag([mp.log(2), mp.log(3)])
    labelled = labels * matrix * labels
    eigenvalues = mp.eigsy(labelled, eigvals_only=True)
    return tuple(float(x) for x in eigenvalues), float(mp.det(labelled))


def check_closed_formula() -> None:
    # Original signs (-1,-1,+1,-1) give alpha=1, epsilon=-1.
    h_closed, _ = ct_hessian(32, 1, -1)
    h_original, first_rank = original.constant_term_hessians()
    assert first_rank == 7
    # The original recurrence stops at order 30, so compare exact prefixes.
    old_cutoff = globals()["CUTOFF"]
    h30 = [Fraction(0), Fraction(0), Fraction(0)]
    for n in range(1, 31):
        moments = [0, 0, 0]
        for k in range(n // 7 + 1):
            rem = n - 7 * k
            if rem % 2:
                continue
            j = rem // 2
            mult = FACTORIALS[n] // (
                FACTORIALS[k] ** 3 * FACTORIALS[j + 4 * k] * FACTORIALS[j]
            )
            term = mult * (-3) ** j
            for power in range(3):
                moments[power] += j**power * term
        alt = 1 if n % 2 else -1
        h30[0] += Fraction(alt * n * moments[0], 32**n)
        h30[1] += Fraction(-alt * moments[1], 32**n)
        h30[2] += Fraction(alt * moments[2], n * 32**n)
    assert tuple(h30) == tuple(h_original[(2, 3)])
    assert old_cutoff == 200 and h_closed[0] != 0


def signed_discriminants():
    t, A, b = sp.symbols("t A b")
    result = {}
    for sign1, sign2 in SIGNS:
        f = A**2 * (t - 1) * (t + 3) - sign1 * b * (1 - 2 * t) ** 2
        g = (1 - 2 * t) * (t + 3) ** 3 + sign2 * A * b**3 * (t - 1)
        resultant = sp.resultant(f, g, t)
        result[sign1, sign2] = sp.Poly(
            sp.cancel(resultant / (A**2 * b**3)), A, b
        )
    return result, A, b


def audit_a8_signs():
    expected = {
        (-1, -1): "INDEFINITE",
        (-1, 1): "NEGATIVE_DEFINITE",
        (1, -1): "SPD",
        (1, 1): "INDEFINITE",
    }
    data = {}
    for signs in SIGNS:
        h, error = ct_hessian(8, *signs)
        status = classify(h, error)
        assert status == expected[signs]
        data[signs] = (h, error)
        print(f"A8_VERTEX_ORBIT_{signs}: {status}")

    h8, _ = data[(1, -1)]
    eig8, det8 = labelled_numerics(h8)
    assert 8.00e-5 < eig8[0] < 8.01e-5
    assert 0.1134 < eig8[1] < 0.1135

    h32, error32 = ct_hessian(32, 1, -1)
    assert classify(h32, error32) == "SPD"
    eig32, det32 = labelled_numerics(h32)
    assert eig8[0] / eig32[0] > 10_400
    assert sqrt(det8) / sqrt(det32) > 362

    normalized = sqrt(det8) / 7
    assert 0.000430 < normalized < 0.000431 < 1
    assert eig8[0] / 7 < normalized

    print("A8_LABEL_HESSIAN_EIGENVALUES:", eig8)
    print("A8_INDEX7_DETERMINANT_UPPER:", normalized)
    print("A8_TO_A32_LAMBDA_MIN_IMPROVEMENT:", eig8[0] / eig32[0])
    return data[(1, -1)]


def audit_finite_range(h8_data) -> None:
    values = sorted({
        2**i * 3**j
        for i in range(13)
        for j in range(9)
        if 2**i * 3**j > 7
    })
    assert len(values) == 112
    assert values[0] == 8 and values[-1] == 26_873_856

    h8, e8 = h8_data
    det8_lower, _ = det_interval(h8, e8)
    spd_count = 0
    for A in values:
        for signs in SIGNS:
            h, error = ct_hessian(A, *signs)
            status = classify(h, error)
            expected = (
                "SPD" if signs == (1, -1)
                else "NEGATIVE_DEFINITE" if signs == (-1, 1)
                else "INDEFINITE"
            )
            assert status == expected
            if status != "SPD":
                continue
            spd_count += 1
            lower, upper = det_interval(h, error)
            assert lower > 0
            # log(2)<1 and log(3)<2 give
            # sqrt(det H_label)/7 < 2 sqrt(det H_uv)/7.
            assert upper < Fraction(49, 4)
            if A != 8:
                assert upper < det8_lower
    assert spd_count == len(values)

    polys, A_symbol, b_symbol = signed_discriminants()
    smooth_hits = []
    zero_hits = []
    for A in values:
        for circuit_signs, polynomial in polys.items():
            value = abs(int(polynomial.eval({A_symbol: A, b_symbol: 3})))
            if value == 0:
                zero_hits.append((A, circuit_signs))
                continue
            residual = value
            while residual % 2 == 0:
                residual //= 2
            while residual % 3 == 0:
                residual //= 3
            if residual == 1:
                smooth_hits.append((A, circuit_signs))
    assert not zero_hits
    assert not smooth_hits

    a8_factors = {
        signs: sp.factorint(abs(int(poly.eval({A_symbol: 8, b_symbol: 3}))))
        for signs, poly in polys.items()
    }
    assert a8_factors == {
        (-1, -1): {3: 2, 97_180_927: 1},
        (-1, 1): {7: 1, 83: 1, 1249: 1, 1301: 1},
        (1, -1): {7: 1, 19: 1, 2_218_549: 1},
        (1, 1): {3: 1, 11: 1, 83: 1, 103: 1, 971: 1},
    }
    delta8 = 874_628_343
    assert a8_factors[-1, -1] == sp.factorint(delta8)
    assert log(8) < log(32)
    assert log(delta8) < log(9_025_567_713_591)

    print("DECLARED_23_UNIT_ENUMERATION_SIZE: 112")
    print("DECLARED_RANGE_A8_CERTIFIED_DETERMINANT_MAXIMUM: TRUE")
    print("DECLARED_RANGE_23_SMOOTH_DISCRIMINANT: NONE")
    print("A8_PRIMITIVE_DISCRIMINANT_FACTORIZATION:", a8_factors[-1, -1])
    print("A8_COEFFICIENT_HEIGHT:", log(8))
    print("A8_GM_DISCRIMINANT_LOG_HEIGHT:", log(delta8))


def report_contract() -> None:
    report = (ROOT / "T4-SIXTERM-INTERIOR-A8-SIGN-OPTIMIZATION-AUDIT.md").read_text(
        encoding="utf-8"
    )
    for phrase in (
        "MINIMUM_DOMINANT_23_UNIT_A: 8",
        "UNIQUE_SPD_VERTEX_SIGN_ORBIT: (alpha,epsilon)=(1,-1)",
        "A8_REACHES_INDEX7_CRITICAL_NORMALIZATION: FALSE",
        "DECLARED_23_UNIT_ENUMERATION_SIZE: 112",
        "DECLARED_RANGE_INDEX7_STRICT_GAIN: NONE",
        "INTERIOR_SIXTERM_THETA_COMMONROY_BRIDGE: OPEN",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert phrase in report


if __name__ == "__main__":
    check_closed_formula()
    a8 = audit_a8_signs()
    audit_finite_range(a8)
    report_contract()
    print("A8_REACHES_INDEX7_CRITICAL_NORMALIZATION: FALSE")
    print("T4_SIXTERM_INTERIOR_A8_SIGN_OPTIMIZATION_AUDIT: PASS")
