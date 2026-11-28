"""Exact checks for the matrix-Spencer contact ideal and primorial obstruction."""

from __future__ import annotations

import importlib.util
from math import factorial, gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MATRIX-SPENCER-CONTACT-IDEAL-PRIMORIAL-AUDIT.md"
SPENCER_PATH = ROOT / "computations" / "check_t4_spencer_normal_coupler_contact.py"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


spencer = load_module("matrix_spencer_base", SPENCER_PATH)
base = spencer.base
z, x = spencer.z, spencer.x


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "FORMAL_CONTACT_IDEAL:                               (u,Z^T)",
        "LOCAL_MINIMUM_GENERATOR_NUMBER:                     2",
        "LOCAL_CONORMAL_RANK_CRITERION:                       EXACT",
        "FINITE_MULTIPLIER_IDEAL_HILBERT_CERTIFICATE:         EXACT_MACAULAY_RANK",
        "SMALL_MULTI_SPENCER_ACTUAL_TOEPLITZ_FULL_RANK:       TRUE",
        "TRANSVERSE_ONLY_NEEDS_NONZERO_CONSTANT:              TRUE",
        "TRANSVERSE_SMITH_IMAGE_FORMULA:                      EXACT",
        "TRANSVERSE_PRIMORIAL_DIVISIBILITY:                   PROVED",
        "DIRECT_INTEGRAL_MATRIX_SPENCER_SUBCRITICAL_HEIGHT:   FALSE",
        "RATIONAL_CONTENT_CANCELLATION_ESCAPE:                OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker


M0 = x**2 - 4 * x * z + 4 * x - 2 * z - 5
M1 = x**2 * z - 8 * x * z + 12 * x - 5 * z - 12


def curve_derivative(polynomial: sp.Expr, order: int) -> sp.Expr:
    curve = polynomial.subs(x, sp.exp(z))
    return sp.expand(sp.diff(curve, z, order).subs(z, 0))


def check_local_and_hilbert_certificate() -> None:
    for multiplier in (M0, M1):
        assert all(curve_derivative(multiplier, h) == 0 for h in range(4))

    conormal = sp.Matrix(
        [
            [sp.diff(multiplier, x).subs({z: 0, x: 1}) for multiplier in (M0, M1)],
            [curve_derivative(multiplier, 4) for multiplier in (M0, M1)],
        ]
    )
    assert conormal == sp.Matrix([[6, 12], [4, 12]])
    assert conormal.det() == 24

    groebner = sp.groebner([M0, M1], x, z, order="lex")
    expected = sp.groebner(
        [6 * x - z**3 - 3 * z**2 - 6 * z - 6, z**4], x, z, order="lex"
    )
    assert groebner == expected


def target_vector(polynomial: sp.Expr, m: int, blocks: int) -> sp.Matrix:
    vector = sp.zeros(m * blocks, 1)
    for (iz, ix), coefficient in sp.Poly(sp.expand(polynomial), z, x).terms():
        assert iz < m and ix < blocks
        vector[ix * m + iz] = coefficient
    return vector


def check_actual_toeplitz_rank() -> None:
    t, source_m, source_blocks = 4, 4, 3
    target_m, target_blocks = 5, 7
    sources = [
        spencer.polynomial_from_vector(vector, source_m, source_blocks)
        for vector in base.jet_matrix(source_m, source_blocks, t).nullspace()
    ]
    assert len(sources) == source_m * source_blocks - t == 8

    columns = []
    for multiplier in (M0, M1):
        for source in sources:
            output = sp.expand(multiplier * sp.diff(spencer.delta_power(source, 1), x))
            spectral_degree = sp.Poly(output, z, x).degree(x)
            for shift in range(target_blocks - spectral_degree):
                columns.append(target_vector(x**shift * output, target_m, target_blocks))

    packet = sp.Matrix.hstack(*columns)
    target_jets = base.jet_matrix(target_m, target_blocks, t)
    assert target_jets * packet == sp.zeros(t, packet.cols)
    assert packet.rank() == target_m * target_blocks - t == 31


def integer_contact_matrix(d: int, q: int, t: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                0 if h < i else factorial(h) // factorial(h - i) * b ** (h - i)
                for b in range(q + 1)
                for i in range(d + 1)
            ]
            for h in range(t)
        ]
    )


def transverse_row(d: int, q: int) -> sp.Matrix:
    return sp.Matrix([[b if i == 0 else 0 for b in range(q + 1) for i in range(d + 1)]])


def determinantal_divisor(matrix: sp.Matrix) -> int:
    smith = smith_normal_form(matrix, domain=ZZ)
    product = 1
    for i in range(matrix.rows):
        product *= abs(int(smith[i, i]))
    return product


def smith_image_gcd(d: int, q: int, t: int) -> int:
    contact = integer_contact_matrix(d, q, t)
    augmented = contact.col_join(transverse_row(d, q))
    assert contact.rank() == t and augmented.rank() == t + 1
    return determinantal_divisor(augmented) // determinantal_divisor(contact)


def primes_below(n: int) -> list[int]:
    return list(sp.primerange(2, n))


def check_smith_and_prime_congruence() -> None:
    cases = {
        (1, 2, 3): 2,
        (1, 2, 4): 6,
        (2, 2, 5): 6,
        (2, 2, 6): 30,
    }
    for (d, q, t), expected_gcd in cases.items():
        contact = integer_contact_matrix(d, q, t)
        ell = transverse_row(d, q)
        for prime in primes_below(t):
            assert all(
                (contact[prime, column] - ell[0, column]) % prime == 0
                for column in range(contact.cols)
            )
        image_gcd = smith_image_gcd(d, q, t)
        primorial = 1
        for prime in primes_below(t):
            primorial *= prime
        assert image_gcd == expected_gcd
        assert image_gcd % primorial == 0


def main() -> None:
    require_markers()
    check_local_and_hilbert_certificate()
    check_actual_toeplitz_rank()
    check_smith_and_prime_congruence()
    print("PASS: matrix Spencer has rational full rank but an integral primorial obstruction")


if __name__ == "__main__":
    main()
