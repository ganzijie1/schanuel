"""Exact checks for the Spencer normal-coupler contact classification."""

from __future__ import annotations

import importlib.util
from math import factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SPENCER-NORMAL-COUPLER-CONTACT-CLASSIFICATION-AUDIT.md"
BASE_PATH = ROOT / "computations" / "check_t4_special_congruence_breaker_toeplitz_nogo.py"


def load_base():
    spec = importlib.util.spec_from_file_location("spencer_base", BASE_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


base = load_base()
z, x = sp.symbols("z x")


def transverse_matrix(m: int, blocks: int, r: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                0 if k < i else sp.Rational(b ** (k - i + 1), factorial(k - i))
                for b in range(blocks)
                for i in range(m)
            ]
            for k in range(r)
        ]
    )


def polynomial_from_vector(vector: sp.Matrix, m: int, blocks: int) -> sp.Expr:
    return sp.expand(
        sum(vector[b * m + i] * z**i * x**b for b in range(blocks) for i in range(m))
    )


def delta(polynomial: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(polynomial, z) + x * sp.diff(polynomial, x))


def delta_power(polynomial: sp.Expr, order: int) -> sp.Expr:
    for _ in range(order):
        polynomial = delta(polynomial)
    return polynomial


def truncated_coefficients(expression: sp.Expr, order: int) -> list[sp.Expr]:
    series = sp.series(expression, z, 0, order).removeO().expand()
    return [series.coeff(z, k) for k in range(order)]


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "FORMAL_CONTACT_CLASSIFICATION:                      NECESSARY_AND_SUFFICIENT",
        "NORMAL_TERM_CONTACT_ORDER:                          T",
        "TANGENTIAL_TERM_CONTACT_ORDER:                      s",
        "MINIMUM_NORMALIZED_COEFFICIENT_COUNT:               T+r",
        "FINITE_AUGMENTED_HERMITE_CERTIFICATE:                EXACT",
        "NORMALIZED_DENOMINATOR_CERTIFICATE:                  SMITH_NORMAL_FORM",
        "SPENCER_COUPLER_PRESERVES_F_T:                       PROVED",
        "SPENCER_COUPLER_CAN_GENERATE_TRANSVERSE_JETS:        PROVED_IN_STABLE_RANGE",
        "ACTIVE_TYPED_SUBCRITICAL_HEIGHT:                     OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def solve_normalized_multiplier(d: int, q: int, t: int, r: int) -> sp.Matrix:
    m, blocks = d + 1, q + 1
    matrix = sp.Matrix.vstack(base.jet_matrix(m, blocks, t), transverse_matrix(m, blocks, r))
    assert matrix.rank() == t + r
    rhs = sp.Matrix([0] * t + [1] + [0] * (r - 1))
    solution, parameters = matrix.gauss_jordan_solve(rhs)
    return solution.subs({parameter: 0 for parameter in parameters})


def check_explicit_multiplier() -> sp.Expr:
    solution = solve_normalized_multiplier(d=3, q=3, t=5, r=2)
    multiplier = polynomial_from_vector(solution, 4, 4)
    expected = (3 * x * z**2 - 12 * x * z + 12 * x + z**3 + 3 * z**2 - 12) / 12
    assert sp.expand(multiplier - expected) == 0

    curve = multiplier.subs(x, sp.exp(z))
    normal = sp.exp(z) * sp.diff(multiplier, x).subs(x, sp.exp(z))
    assert truncated_coefficients(curve, 5) == [0] * 5
    assert truncated_coefficients(normal, 2) == [1, 0]
    return multiplier


def check_finite_preservation_and_transverse_recovery(multiplier: sp.Expr) -> None:
    source_m, source_blocks, t, r, order = 4, 4, 5, 2, 1
    source_jets = base.jet_matrix(source_m, source_blocks, t)
    transverse_outputs = []

    for vector in source_jets.nullspace():
        source = polynomial_from_vector(vector, source_m, source_blocks)
        output = sp.expand(multiplier * sp.diff(delta_power(source, order), x))
        curve = output.subs(x, sp.exp(z))
        assert truncated_coefficients(curve, t) == [0] * t
        normal = sp.exp(z) * sp.diff(output, x).subs(x, sp.exp(z))
        transverse_outputs.append(truncated_coefficients(normal, r))

    assert sp.Matrix(transverse_outputs).T.rank() == r


def check_augmented_stable_range() -> None:
    for d, q, t, r in ((3, 3, 5, 2), (5, 3, 7, 3), (6, 4, 9, 3)):
        assert d + 1 > r
        assert t <= (d + 1 - r) * (q + 1) + r
        augmented = sp.Matrix.vstack(
            base.jet_matrix(d + 1, q + 1, t),
            transverse_matrix(d + 1, q + 1, r),
        )
        assert augmented.rank() == t + r


def main() -> None:
    require_markers()
    multiplier = check_explicit_multiplier()
    check_finite_preservation_and_transverse_recovery(multiplier)
    check_augmented_stable_range()
    print("PASS: Spencer normal coupler preserves F_T and restores transverse channels")


if __name__ == "__main__":
    main()

