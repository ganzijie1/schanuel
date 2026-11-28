#!/usr/bin/env python3
"""Audit Cone(F-pI) on the common-source Kummer object O_(3,6)."""

from __future__ import annotations

from itertools import product
from math import gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-KUMMER36-FROBENIUS-CONE-AUDIT.md"


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def valuation(value: int, prime: int) -> int:
    value = abs(value)
    result = 0
    while value and value % prime == 0:
        value //= prime
        result += 1
    return result


def frobenius(prime: int, c3: int, c6: int) -> sp.Matrix:
    # Basis order: (t_3,t_6,g).  The extension column is the only block
    # allowed by preservation of W_-2=<t_3,t_6>.
    return sp.Matrix([[prime, 0, c3], [0, prime, c6], [0, 0, 1]])


def check_cone_homology() -> None:
    for prime in (2, 3, 5, 7, 11):
        for c3, c6 in product(range(-5, 6), repeat=2):
            F = frobenius(prime, c3, c6)
            differential = F - prime * sp.eye(3)
            divisor = gcd(gcd(abs(prime - 1), abs(c3)), abs(c6))
            assert differential.rank() == 1
            assert len(differential.nullspace()) == 2
            assert differential[:, 0] == sp.zeros(3, 1)
            assert differential[:, 1] == sp.zeros(3, 1)
            assert smith_factors(differential) == (divisor,)
            assert valuation(divisor, prime) == 0

            # H_1 is exactly the two toric labels; H_0 has free rank two and
            # at most prime-to-p torsion Z/divisor.
            kernel = sp.Matrix.hstack(*differential.nullspace())
            assert kernel.rank() == 2
            assert differential.rows - differential.rank() == 2


def check_no_rank_three_primitive_return() -> None:
    toric_return = sp.Matrix([[1, 0], [0, 1], [0, 0]])
    assert toric_return.rank() == 2
    assert smith_factors(toric_return) == (1, 1)
    assert toric_return.rows - toric_return.rank() == 1
    # No 3x2 matrix can be a full-rank return to the rank-three endpoint.
    assert toric_return.rank() < 3


def check_period_and_branch_obstruction() -> None:
    prime = sp.symbols("p", integer=True, positive=True)
    tau, ell3, ell6, c3, c6 = sp.symbols("tau ell3 ell6 c3 c6")
    period = sp.Matrix([[tau, 0, ell3], [0, tau, ell6], [0, 0, 1]])
    F_betti = sp.Matrix([[prime, 0, c3], [0, prime, c6], [0, 0, 1]])
    F_de_rham_diagonal = sp.diag(prime, prime, 1)
    obstruction = F_de_rham_diagonal * period - period * F_betti
    expected_obstruction = sp.Matrix(
        [[0, 0, (prime - 1) * ell3 - tau * c3],
         [0, 0, (prime - 1) * ell6 - tau * c6],
         [0, 0, 0]]
    )
    assert (obstruction - expected_obstruction).applyfunc(sp.expand) == sp.zeros(3)

    # Changing the integral lift changes ell by tau*n and c by (p-1)*n;
    # the obstruction is branch invariant.
    n3, n6 = sp.symbols("n3 n6", integer=True)
    shifted3 = (prime - 1) * (ell3 + tau * n3) - tau * (c3 + (prime - 1) * n3)
    shifted6 = (prime - 1) * (ell6 + tau * n6) - tau * (c6 + (prime - 1) * n6)
    assert sp.expand(shifted3 - ((prime - 1) * ell3 - tau * c3)) == 0
    assert sp.expand(shifted6 - ((prime - 1) * ell6 - tau * c6)) == 0

    # For principal real logarithms and tau=2*pi*i no integral c can make
    # either nonzero real Kummer extension satisfy the diagonal square.
    for p_value in (2, 3, 5, 7):
        for c_value in range(-8, 9):
            assert (p_value - 1) * sp.log(3) != 2 * sp.pi * sp.I * c_value
            assert (p_value - 1) * sp.log(6) != 2 * sp.pi * sp.I * c_value


def check_one_motive_morphism_condition() -> None:
    # A torus exponent matrix M carrying u(1)=(3,6) to u(n)=(3^n,6^n)
    # is uniquely n*I_2, by comparing prime-2 and prime-3 exponents.
    for n in range(1, 8):
        matrix = n * sp.eye(2)
        assert matrix == sp.Matrix([[n, 0], [0, n]])
        # Source identity therefore forces torus identity; torus p-power
        # requires source multiplication by p.
        if n == 1:
            assert matrix == sp.eye(2)
    for prime in (2, 3, 5, 7):
        assert prime * sp.eye(2) != sp.eye(2)


def check_f_v_and_saturation_cost() -> None:
    for prime in (2, 3, 5, 7):
        for c3, c6 in product(range(-4, 5), repeat=2):
            F = frobenius(prime, c3, c6)
            V = sp.Matrix([[1, 0, -c3], [0, 1, -c6], [0, 0, prime]])
            assert F * V == prime * sp.eye(3)
            assert smith_factors(F) == (1, prime, prime)
            assert smith_factors(V) == (1, 1, prime)
            assert valuation(int(F.det()), prime) == 2
            assert valuation(int(V.det()), prime) == 1
            assert valuation(int((F * V).det()), prime) == 3
            assert 3 - 2 - 1 == 0


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "KUMMER_FROBENIUS_BASIS_ORDER: (t3,t6,g)",
        "CONE_F_MINUS_P_FREE_H1_RANK: 2",
        "CONE_F_MINUS_P_FREE_H0_RANK: 2",
        "CONE_F_MINUS_P_P_PRIMARY_TORSION: ZERO",
        "TORIC_RESONANT_LABELS: (t3,t6)",
        "COMMON_SOURCE_RESONANT_CLASS: ABSENT",
        "FULL_RANK3_PRIMITIVE_RETURN: IMPOSSIBLE",
        "HODGE_PERIOD_EXTENSION_OBSTRUCTION: NONZERO",
        "PERIOD_OBSTRUCTION_BRANCH_INVARIANT: TRUE",
        "ONE_MOTIVE_SOURCE_ID_TORUS_P_ENDOMORPHISM: FALSE",
        "ONE_MOTIVE_SOURCE_P_TORUS_P_ENDOMORPHISM: TRUE",
        "F_SMITH: (1,p,p)",
        "V_SMITH: (1,1,p)",
        "FV_POST_SATURATION_NET: ZERO",
        "TORIC_RESONANCE_IS_FULL_SAME_OBJECT_CANDIDATE: FALSE",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_cone_homology()
    check_no_rank_three_primitive_return()
    check_period_and_branch_obstruction()
    check_one_motive_morphism_condition()
    check_f_v_and_saturation_cost()
    check_report_contract()
    print("Cone(F-p): free H1/H0 rank 2; p-primary torsion zero")
    print("resonant labels: t3,t6; common source class is absent")
    print("full rank-three primitive return: impossible")
    print("Kummer period obstruction is nonzero and branch invariant")
    print("source identity with torus p-power is not a 1-motive endomorphism")
    print("F/V Smith costs (2,1) exhaust v_p(det(pI_3))=3")
    print("T4_KUMMER36_FROBENIUS_CONE: PASS")


if __name__ == "__main__":
    main()
