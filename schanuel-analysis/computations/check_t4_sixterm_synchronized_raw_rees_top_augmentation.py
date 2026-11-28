#!/usr/bin/env python3
"""Check synchronized raw-to-Rees top augmentation and q-naturality."""

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_gamma_homotopy_corrected_production_transfer import (
    corrected_transfer,
)


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "T4-SIXTERM-SYNCHRONIZED-RAW-REES-TOP-AUGMENTATION-AUDIT.md"


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def top_augmentation(section: sp.Matrix, colour: int, height: int) -> sp.Matrix:
    # For f=U, Q_H has basis 1,U,...,U^(H-1), and the synchronized
    # selected normal flag is the identity matrix of rank H=h+1.
    colour_section = section[:, colour]
    return sp.kronecker_product(colour_section, sp.eye(height))


def check_fixed_height_q_naturality() -> None:
    for q in range(6):
        old, new, j0, _j1, _homotopy, _simple, corrected = corrected_transfer(q)
        for height in range(1, 7):
            identity = sp.eye(height)
            a_old = top_augmentation(old[3], 0, height)
            a_new = top_augmentation(new[3], 0, height)
            s_h = sp.kronecker_product(corrected, identity)
            j_h = sp.kronecker_product(j0, identity)

            # The emitted arrow is primitive and its literal quotient
            # readout is the complete synchronized H-layer flag.
            quotient = sp.kronecker_product(new[4][0, :], identity)
            old_quotient = sp.kronecker_product(old[4][0, :], identity)
            assert old_quotient * a_old == identity
            assert quotient * a_new == identity
            assert smith_factors(a_old) == (1,) * height

            # Corrected adjacent transport makes the raw/top square strict.
            assert s_h * a_old == a_new
            assert quotient * s_h * a_old == identity

            # The original production continuation kills the old top class
            # in the next quotient, so it cannot make the square commute.
            assert quotient * j_h * a_old == sp.zeros(height)
            assert j_h * a_old != a_new

            # The top readout annihilates every target boundary.
            boundary_h = sp.kronecker_product(new[0], identity)
            assert quotient * boundary_h == sp.zeros(height, boundary_h.cols)


def check_depth_projective_compatibility() -> None:
    # Theta_(H+1) has coefficients (c_0,...,c_H); quotient truncation drops
    # the last normal layer and gives Theta_H exactly.
    for height in range(1, 8):
        truncation = sp.zeros(height, height + 1)
        truncation[:, :height] = sp.eye(height)
        theta_next = sp.eye(height + 1)
        theta_now = sp.eye(height)
        raw_prefix = sp.zeros(height + 1, height)
        raw_prefix[:height, :] = sp.eye(height)
        assert truncation * theta_next * raw_prefix == theta_now

        # There is an R-module basis inclusion, but for f=U it is not an
        # R[U]-module/ring map: U^H=0 below and U^H!=0 above.
        u_below = sp.zeros(height)
        for i in range(height - 1):
            u_below[i + 1, i] = 1
        u_above = sp.zeros(height + 1)
        for i in range(height):
            u_above[i + 1, i] = 1
        inclusion = raw_prefix
        assert u_above * inclusion != inclusion * u_below


def check_budget() -> None:
    t0 = sp.Rational(6, 5)
    rho = sp.Rational(3, 5)
    u = sp.Rational(27, 20)
    assert 2 * rho == t0
    assert t0 < u
    assert u - t0 == sp.Rational(3, 20)
    assert rho > sp.Rational(1, 2)


def check_audit_anchors() -> None:
    text = AUDIT.read_text(encoding="utf-8")
    anchors = (
        "SYNCHRONIZED_DEPTH:                              H=h+1=B_N+1",
        "RAW_TO_LITERAL_TOP_A_QH:                        CONSTRUCTED_EXTERNAL_ARROW",
        "FIXED_N_CORRECTED_ADJACENT_NATURALITY:           PROVED STRICT",
        "UNCORRECTED_PRODUCTION_ADJACENT_NATURALITY:      IMPOSSIBLE NONZERO",
        "CROSS_H_FORWARD_RING_NATURALITY:                 FALSE",
        "CROSS_H_PROJECTIVE_TRUNCATION_COMPATIBILITY:     TRUE",
        "ARBITRARY_RELATION_FOUR_FACE_COMPARISON:          OPEN",
        "ACTUAL_WEIGHTED_T2_SAME_COLUMNS_CONSUMER:         OPEN",
        "SCHANUEL_PROVED:                                 FALSE",
        "S_(q,0)i_q=i_(q+1)",
        "tau_(H+1,H) Theta_(H+1)(P)=Theta_H(P)",
    )
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    check_fixed_height_q_naturality()
    check_depth_projective_compatibility()
    check_budget()
    check_audit_anchors()
    print("fixed-N synchronized raw/Rees top augmentation: primitive rank H")
    print("corrected adjacent q-naturality: strict")
    print("uncorrected production q-naturality: impossible nonzero")
    print("cross-H naturality: projective truncation only")
    print("T4_SIXTERM_SYNCHRONIZED_RAW_REES_TOP_AUGMENTATION: PASS")


if __name__ == "__main__":
    main()
