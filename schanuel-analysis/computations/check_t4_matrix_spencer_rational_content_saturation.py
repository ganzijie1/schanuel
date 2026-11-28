"""Exact Smith audit of rational Spencer multipliers times an integral source."""

from __future__ import annotations

import importlib.util
from collections import Counter
from math import gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MATRIX-SPENCER-RATIONAL-CONTENT-SATURATION-AUDIT.md"
BASE_PATH = ROOT / "computations" / "check_t4_matrix_spencer_contact_ideal_primorial.py"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


previous = load_module("matrix_spencer_primorial", BASE_PATH)
spencer = previous.spencer
base = previous.base
z, x = previous.z, previous.x
M0, M1 = previous.M0, previous.M1


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "SOURCE_CONTACT_LATTICE_SATURATED:                   TRUE",
        "NORMALIZED_RATIONAL_OUTPUT_RANK:                    31",
        "TARGET_CONTACT_KERNEL_RANK:                         31",
        "CLEARED_OUTPUT_SMITH_FACTORS:                       1^10,2^10,4^8,12,24^2",
        "INTEGRAL_NORMALIZED_IMAGE_SMITH_FACTORS:             1^29,2^2",
        "INTEGRAL_NORMALIZED_IMAGE_INDEX:                     4",
        "DERIVATIVE_CONTENT_CANCELLATION_EXISTS:              TRUE",
        "DERIVATIVE_CONTENT_CANCELLATION_COMPLETE:            FALSE",
        "RESIDUAL_PRIMARY_OBSTRUCTION:                        2",
        "ASYMPTOTIC_EXTRAPOLATION:                            NONE",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def primitive_polynomial(vector: sp.Matrix) -> sp.Expr:
    polynomial = spencer.polynomial_from_vector(vector, 4, 3)
    coefficients = sp.Poly(polynomial, z, x).coeffs()
    denominator = sp.ilcm(*[coefficient.q for coefficient in coefficients])
    polynomial = sp.Poly(sp.expand(denominator * polynomial), z, x)
    content = sp.igcd(*[abs(int(coefficient)) for coefficient in polynomial.coeffs()])
    return sp.expand(polynomial.as_expr() / content)


def coefficient_vector(polynomial: sp.Expr, m: int, blocks: int) -> sp.Matrix:
    vector = sp.zeros(m * blocks, 1)
    for (iz, ix), coefficient in sp.Poly(sp.expand(polynomial), z, x).terms():
        assert iz < m and ix < blocks
        vector[ix * m + iz] = coefficient
    return vector


def smith_factors(matrix: sp.Matrix) -> list[int]:
    hermite = hermite_normal_form(matrix)
    smith = smith_normal_form(hermite, domain=ZZ)
    return [
        abs(int(smith[i, i]))
        for i in range(min(smith.rows, smith.cols))
        if smith[i, i] != 0
    ]


def saturated_source_basis() -> list[sp.Expr]:
    polynomials = [
        primitive_polynomial(vector)
        for vector in base.jet_matrix(4, 3, 4).nullspace()
    ]
    assert len(polynomials) == 8
    naive = sp.Matrix.hstack(
        *[coefficient_vector(polynomial, 4, 3) for polynomial in polynomials]
    )
    assert smith_factors(naive).count(3) == 1

    p0, p4 = polynomials[0], polynomials[4]
    pnew = sp.expand((p0 + 2 * p4) / 3)
    assert pnew == 2 * x**2 + 2 * x - 3 * z**3 - 5 * z**2 - 6 * z - 4
    polynomials[0] = pnew

    saturated = sp.Matrix.hstack(
        *[coefficient_vector(polynomial, 4, 3) for polynomial in polynomials]
    )
    assert smith_factors(saturated) == [1] * 8
    return polynomials


def cleared_output_matrix(sources: list[sp.Expr]) -> sp.Matrix:
    columns = []
    # 12*(M0/6)=2*M0 and 12*(M1/12)=M1.
    for factor, multiplier in ((2, M0), (1, M1)):
        for source in sources:
            quotient = sp.diff(spencer.delta_power(source, 1), x)
            output = sp.expand(factor * multiplier * quotient)
            spectral_degree = sp.Poly(output, z, x).degree(x)
            for shift in range(7 - spectral_degree):
                columns.append(coefficient_vector(x**shift * output, 5, 7))
    return sp.Matrix.hstack(*columns)


def check_smith_intersection() -> None:
    sources = saturated_source_basis()
    cleared = cleared_output_matrix(sources)
    assert cleared.shape == (35, 70)

    factors = smith_factors(cleared)
    assert len(factors) == 31
    assert Counter(factors) == Counter({1: 10, 2: 10, 4: 8, 12: 1, 24: 2})

    integral_normalized = [factor // gcd(factor, 12) for factor in factors]
    assert Counter(integral_normalized) == Counter({1: 29, 2: 2})
    index = 1
    for factor in integral_normalized:
        index *= factor
    assert index == 4


def check_content_witnesses() -> None:
    pgood = 6 * x - z**3 - 3 * z**2 - 6 * z - 6
    pbad = 2 * x * z - z**3 - 2 * z**2 - 2 * z
    contact = base.jet_matrix(4, 3, 4)
    assert contact * coefficient_vector(pgood, 4, 3) == sp.zeros(4, 1)
    assert contact * coefficient_vector(pbad, 4, 3) == sp.zeros(4, 1)

    qgood = sp.expand(sp.diff(spencer.delta_power(pgood, 1), x))
    qbad = sp.expand(sp.diff(spencer.delta_power(pbad, 1), x))
    assert qgood == 6
    assert qbad == 2 * (z + 1)
    assert sp.Poly(sp.expand(M0 * qgood / 6), z, x).as_expr() == M0

    bad_output = sp.Poly(sp.expand(M0 * qbad / 6), z, x)
    assert any(coefficient.q == 3 for coefficient in bad_output.coeffs())
    assert qbad.subs({z: 0, x: 1}) == 2


def main() -> None:
    require_markers()
    check_smith_intersection()
    check_content_witnesses()
    print("PASS: source derivative content cancels most, but not all, normalized denominators")


if __name__ == "__main__":
    main()
