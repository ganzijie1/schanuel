"""Checks for stable top-conormal survival in the Roy short body."""

from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path

import sympy as sp

from check_t4_growing_level_top_smith_rankone import (
    origin_matrix,
    read_on_kernel,
    saturated_kernel_rows,
    specialization_rows,
)
from check_t4_stable_return_smith_spectrum import truncated_log_covector


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-STABLE-TOP-CONORMAL-SHORTBODY-SURVIVAL-AUDIT.md"


def integer_null_vector(row):
    basis = sp.Matrix([row]).nullspace()
    assert basis
    vector = basis[0]
    denominator = sp.ilcm(*[entry.q for entry in vector])
    return [int(denominator * entry) for entry in vector]


def check_target_and_source_reads():
    A, B, T, c = 2, 3, 8, 3
    kernel = saturated_kernel_rows(origin_matrix(A, B, T))
    image = read_on_kernel(specialization_rows(A, B, c), kernel)
    conormal, modulus, _loss = truncated_log_covector(A, T, c)
    raw_read = [
        sum(conormal[i] * image[i][j] for i in range(A + 1))
        for j in range(len(image[0]))
    ]
    assert conormal == [315, 3996, -17920]
    assert modulus == 16
    assert all(value % modulus == 0 for value in raw_read)

    target_integer_read = [value // modulus for value in raw_read]
    source_content = reduce(gcd, map(abs, target_integer_read))
    primitive_source_read = [value // source_content for value in target_integer_read]
    assert source_content == 4
    assert reduce(gcd, map(abs, primitive_source_read)) == 1

    # A nonzero return can lie in the exact conormal kernel.
    z_zero = integer_null_vector(raw_read)
    returned = [
        sum(image[i][j] * z_zero[j] for j in range(len(z_zero)))
        for i in range(A + 1)
    ]
    assert any(returned)
    assert sum(x * y for x, y in zip(conormal, returned)) == 0

    # The conormal is nonzero on the source, so exact survival is possible
    # algebraically, but is not forced for a Roy-short point.
    j = next(i for i, value in enumerate(primitive_source_read) if value)
    exact_value = primitive_source_read[j]
    assert exact_value != 0

    # Exact nonzero and finite source reduction are distinct: M*e_j has a
    # nonzero integer read but zero residue modulo M.
    M = 17
    assert M * exact_value != 0
    assert (M * exact_value) % M == 0
    assert any(value % M for value in primitive_source_read)
    return A, B, T, kernel, conormal


def multiply_by_w_minus_three(vector, A, B_minus_one):
    """Coefficient rows are ordered by W-degree then Z-degree."""
    width = A + 1
    result = [0] * ((B_minus_one + 2) * width)
    for j in range(B_minus_one + 1):
        for i in range(width):
            value = vector[j * width + i]
            result[j * width + i] -= 3 * value
            result[(j + 1) * width + i] += value
    return result


def check_w_minus_three_origin_family():
    A, B, T = 2, 3, 8
    q_kernel = saturated_kernel_rows(origin_matrix(A, B - 1, T))
    assert len(q_kernel) == (A + 1) * B - T == 1
    q = q_kernel[0]
    p = multiply_by_w_minus_three(q, A, B - 1)
    assert any(p)

    origin_p = sp.Matrix(origin_matrix(A, B, T)) * sp.Matrix(p)
    assert origin_p == sp.zeros(T, 1)
    return_p = sp.Matrix(specialization_rows(A, B, 3)) * sp.Matrix(p)
    assert return_p == sp.zeros(A + 1, 1)

    conormal, _modulus, _loss = truncated_log_covector(A, T, 3)
    assert sum(conormal[i] * int(return_p[i]) for i in range(A + 1)) == 0


def check_active_exponents():
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)
    s1 = Fraction(33, 50)
    delta = Fraction(1, 1)
    ambient = t0 + t1
    exceptional = 2 * u - delta
    return_zero_codimension = t0
    assert ambient == Fraction(9, 5)
    assert exceptional == Fraction(17, 10)
    assert return_zero_codimension < exceptional < ambient
    assert s1 < u
    # A fixed quotient has log order exponent u, versus analytic-cell log
    # exponent 2u.  It cannot force quotient mixing by largest-cell count.
    assert u < 2 * u


def report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "TARGET_COKERNEL_CHARACTER_PULLBACK_TO_ORIGIN_LATTICE: TRIVIAL",
        "TARGET_INTEGER_READ_AND_FINITE_SOURCE_REDUCTION:      DISTINCT",
        "NONZERO_RETURN_IMPLIES_CONORMAL_NONZERO:              FALSE",
        "W_MINUS_3_SHORT_FAMILY_TARGET_READ:                   ZERO",
        "W_MINUS_3_SHORT_FAMILY_RANK_EXPONENT:                 9/5",
        "KNOWN_SHORT_EXCEPTIONAL_CODIMENSION_EXPONENT:         17/10",
        "r(P)=a dot R_3(P)",
        "tau(P)=r(P)/m",
        "P(Z,W)=(W-3)Q(Z,W)",
        "dim S_Q>=L_Q-O(U^2/Delta)",
        "StableTopConormalShortBodySurvival(N)",
        "PrimitiveSourceResidueSurvival(N)",
        "STABLE_TOP_CONORMAL_SHORTBODY_SURVIVAL:                OPEN",
        "SCHANUEL_PROVED:                                       FALSE",
    ]
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    check_target_and_source_reads()
    check_w_minus_three_origin_family()
    check_active_exponents()
    report_contract()
    print("PASS: fixed-level conormal divisibility does not force Roy-short survival")
