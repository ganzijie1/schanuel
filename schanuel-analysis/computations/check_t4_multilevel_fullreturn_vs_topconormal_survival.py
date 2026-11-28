"""Checks multilevel complete-return survival versus scalar conormal survival."""

from fractions import Fraction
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
REPORT = ROOT / "T4-MULTILEVEL-FULLRETURN-VERSUS-TOPCONORMAL-SURVIVAL-AUDIT.md"


def stacked_return(A, B, levels, kernel):
    blocks = []
    for c in levels:
        blocks.extend(read_on_kernel(specialization_rows(A, B, c), kernel))
    return sp.Matrix(blocks)


def stacked_conormal(A, B, T, levels, kernel):
    rows = []
    for c in levels:
        image = read_on_kernel(specialization_rows(A, B, c), kernel)
        conormal, _modulus, _loss = truncated_log_covector(A, T, c)
        rows.append([
            sum(conormal[i] * image[i][j] for i in range(A + 1))
            for j in range(len(image[0]))
        ])
    return sp.Matrix(rows)


def coefficient_vector_from_kernel_coordinates(kernel, coordinates):
    K = sp.Matrix(kernel).T
    return K * coordinates


def check_exact_small_model():
    # q=3, K=2, T=3 satisfies (q-1)K>T.
    A, B, T = 2, 4, 3
    levels = [3, 9]
    q = A + 1
    kernel = saturated_kernel_rows(origin_matrix(A, B, T))
    d = len(kernel)
    assert d == q * (B + 1) - T

    E = stacked_return(A, B, levels, kernel)
    G = stacked_conormal(A, B, T, levels, kernel)
    assert E.rank() >= q * len(levels) - T
    assert G.rank() <= len(levels)

    # Dimension proves ker(G) is not contained in ker(E).  Find an exact
    # witness and verify it in coefficient coordinates.
    assert d - G.rank() > d - E.rank()
    witness = None
    for z in G.nullspace():
        if E * z != sp.zeros(E.rows, 1):
            witness = z
            break
    assert witness is not None
    denominator = sp.ilcm(*[entry.q for entry in witness])
    z = denominator * witness
    assert G * z == sp.zeros(G.rows, 1)
    assert E * z != sp.zeros(E.rows, 1)

    P = coefficient_vector_from_kernel_coordinates(kernel, z)
    assert sp.Matrix(origin_matrix(A, B, T)) * P == sp.zeros(T, 1)
    assert any(
        sp.Matrix(specialization_rows(A, B, c)) * P != sp.zeros(q, 1)
        for c in levels
    )


def check_common_return_kernel_dimension():
    for A, B, T, levels in (
        (1, 4, 3, [2, 3]),
        (2, 5, 4, [2, 3, 5]),
        (3, 6, 5, [2, 3, 5]),
    ):
        q = A + 1
        kernel = saturated_kernel_rows(origin_matrix(A, B, T))
        E = stacked_return(A, B, levels, kernel)
        assert E.rank() >= q * len(levels) - T

        # In the full coefficient space the stacked evaluation map is a
        # Vandermonde tensor identity and has exact rank qK.
        full = []
        identity_kernel = sp.eye(q * (B + 1)).tolist()
        for c in levels:
            full.extend(read_on_kernel(specialization_rows(A, B, c), identity_kernel))
        assert sp.Matrix(full).rank() == q * len(levels)
        assert q * (B + 1) - sp.Matrix(full).rank() == q * (B - len(levels) + 1)


def check_active_exponents():
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)
    exceptional = 2 * u - 1
    assert exceptional == Fraction(17, 10)
    for kappa in (Fraction(51, 100), Fraction(11, 20), Fraction(3, 5)):
        assert Fraction(1, 2) < kappa <= t1
        assert t0 + kappa > exceptional
        assert t0 + kappa > u
        # One scalar row per level remains far below the exceptional
        # codimension; complete returns have q rows per level.
        assert kappa < exceptional


def check_report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "MULTILEVEL_COMPLETE_RETURN_RANK_LOWER_BOUND:       qK-T",
        "ACTIVE_FULL_RETURN_SHORTBODY_SURVIVAL:             PROVED",
        "FULL_RETURN_SURVIVAL_IMPLIES_TOP_CONORMAL_SURVIVAL: FALSE",
        "COMMON_TOP_CONORMAL_KERNEL_WITH_NONZERO_RETURN:     PROVED",
        "REQUIRED_REPAIR:                                    LARGE_ORDER_CONORMAL_MULTIPLICITY",
        "rank E_C >= qK-T",
        "dim E_C(S_short)>=qK-T-C",
        "(q-1)K>T",
        "LargeOrderConormalMultiplicity(N)",
        "STABLE_TOP_CONORMAL_SHORTBODY_SURVIVAL:             OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ]
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    check_exact_small_model()
    check_common_return_kernel_dimension()
    check_active_exponents()
    check_report_contract()
    print("T4_MULTILEVEL_FULLRETURN_SURVIVAL=PASS")
    print("TOP_CONORMAL_SURVIVAL_FROM_FULLRETURN=FALSE")
    print("LARGE_ORDER_CONORMAL_MULTIPLICITY=OPEN")
    print("SCHANUEL_PROVED=FALSE")
