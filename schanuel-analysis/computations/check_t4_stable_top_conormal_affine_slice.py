"""Checks for the stable top-conormal affine-slice audit."""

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
REPORT = ROOT / "T4-STABLE-TOP-CONORMAL-AFFINE-SLICE-AUDIT.md"


def multiply_by_w_minus_three(vector, A, B_minus_one):
    width = A + 1
    result = [0] * ((B_minus_one + 2) * width)
    for j in range(B_minus_one + 1):
        for i in range(width):
            value = vector[j * width + i]
            result[j * width + i] -= 3 * value
            result[(j + 1) * width + i] += value
    return result


def exact_source_read():
    A, B, T, c = 2, 3, 8, 3
    kernel = saturated_kernel_rows(origin_matrix(A, B, T))
    image = read_on_kernel(specialization_rows(A, B, c), kernel)
    conormal, modulus, _ = truncated_log_covector(A, T, c)
    raw = [
        sum(conormal[i] * image[i][j] for i in range(A + 1))
        for j in range(len(kernel))
    ]
    tau = [value // modulus for value in raw]
    source_content = reduce(gcd, map(abs, tau))
    primitive = [value // source_content for value in tau]

    assert conormal == [315, 3996, -17920]
    assert modulus == 16
    assert source_content == 4
    assert primitive == [-103, 87156, 229813368, 1670967194287]
    assert reduce(gcd, map(abs, primitive)) == 1
    assert not any(abs(value) == 1 for value in primitive)

    # tau takes values in 4Z, so tau(P)=1 is impossible.  The primitive row
    # does have a unit affine slice; this exact Bezout vector is one point.
    z = [-33847, -40, 0, 0]
    assert sum(x * y for x, y in zip(primitive, z)) == 1
    assert sum(x * y for x, y in zip(tau, z)) == source_content
    polynomial = [
        sum(z[j] * kernel[j][i] for j in range(len(kernel)))
        for i in range(len(kernel[0]))
    ]
    assert sp.Matrix(origin_matrix(A, B, T)) * sp.Matrix(polynomial) == sp.zeros(T, 1)
    assert max(map(abs, polynomial)) == 1648416
    return A, B, T, kernel


def ideal_codimension(A, B, T, kernel):
    q_kernel = saturated_kernel_rows(origin_matrix(A, B - 1, T))
    ideal_vectors = [multiply_by_w_minus_three(row, A, B - 1) for row in q_kernel]
    assert all(
        sp.Matrix(origin_matrix(A, B, T)) * sp.Matrix(row) == sp.zeros(T, 1)
        for row in ideal_vectors
    )
    assert all(
        sp.Matrix(specialization_rows(A, B, 3)) * sp.Matrix(row) == sp.zeros(A + 1, 1)
        for row in ideal_vectors
    )
    assert sp.Matrix(kernel).rank() == 4
    assert sp.Matrix(ideal_vectors).rank() == 1
    assert sp.Matrix(kernel).rank() - sp.Matrix(ideal_vectors).rank() == A + 1


def farkas_polar_identity():
    A = sp.Matrix([[2, -1, 0], [0, 1, 1]])
    y = sp.Matrix([3, -2])
    residual = sp.Matrix([1, 0, -1])
    g = A.T * y + residual
    x = sp.Matrix([0, 1, -2])
    assert (g.dot(x)) == 1
    lhs = abs(int(y.dot(A * x))) + abs(int(residual.dot(x)))
    assert 1 <= lhs
    # Exact holder bound used in the report.
    y_l1 = sum(abs(int(v)) for v in y)
    ax_inf = max(abs(int(v)) for v in A * x)
    r_l1 = sum(abs(int(v)) for v in residual)
    x_inf = max(abs(int(v)) for v in x)
    assert abs(int(g.dot(x))) <= y_l1 * ax_inf + r_l1 * x_inf


def active_ledger():
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)
    delta = Fraction(1)
    ambient = t0 + t1
    origin_rank = u
    ideal_entropy = t0 + delta
    analytic_entropy = 2 * u
    scalar_entropy = delta
    raw_conormal_height = t0 + u

    assert ambient == Fraction(9, 5)
    assert origin_rank < ambient
    assert ideal_entropy == Fraction(11, 5)
    assert analytic_entropy == Fraction(27, 10)
    assert analytic_entropy - ideal_entropy == Fraction(1, 2)
    assert analytic_entropy - scalar_entropy == Fraction(17, 10)
    assert raw_conormal_height == Fraction(51, 20)
    assert u < raw_conormal_height < analytic_entropy


def report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "LITERAL_TAU_EQUALS_ONE_AFFINE_SLICE:                 MAY_BE_EMPTY",
        "PRIMITIVE_G_EQUALS_ONE_AFFINE_SLICE:                 NONEMPTY_ABSTRACTLY",
        "HOMOGENEOUS_AFFINE_BOX_DIFFERENCES_ON_G_EQUALS_ONE: G_EQUALS_ZERO",
        "ACTIVE_IDEAL_EXCLUSION_EXPONENT_GAP:                 MINUS_ONE_HALF",
        "AFFINE_FARKAS_POLAR_SEPARATION:                      NOT_SUPPLIED",
        "tau=c_tau g",
        "r Delta > log B_box",
        "1 <= ||y||_1 epsilon + H ||r||_1",
        "AffineConormalRoySelection(N)",
        "STABLE_TOP_CONORMAL_SHORTBODY_SURVIVAL:              OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ]
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    A, B, T, kernel = exact_source_read()
    ideal_codimension(A, B, T, kernel)
    farkas_polar_identity()
    active_ledger()
    report_contract()
    print("PASS: affine conormal selection needs new covering and polar input")
