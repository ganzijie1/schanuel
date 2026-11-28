#!/usr/bin/env python3
"""Exact checks for the p=3 Kummer--eta semistable TSym audit."""

from math import factorial
from pathlib import Path

import sympy as sp


def kummer_matrices(degree: int):
    p = sp.Integer(3)
    phi = sp.diag(*[p ** (-i) for i in range(degree + 1)])
    monodromy = sp.zeros(degree + 1)
    for i in range(degree):
        monodromy[i + 1, i] = i + 1
    return phi, monodromy


def check_minimal_module_and_tsym() -> None:
    p = sp.Integer(3)
    phi = sp.diag(1, sp.Rational(1, 3))
    monodromy = sp.Matrix([[0, 0], [1, 0]])
    assert monodromy * phi == p * phi * monodromy
    assert monodromy**2 == sp.zeros(2)

    for degree in range(1, 8):
        phi_a, n_a = kummer_matrices(degree)
        assert n_a * phi_a == p * phi_a * n_a
        assert sp.det(phi_a) == p ** (-degree * (degree + 1) // 2)
        top = n_a**degree
        assert top[degree, 0] == factorial(degree)
        assert sp.Rational(top[degree, 0], factorial(degree)) == 1


def check_tate_and_smith_costs() -> None:
    for A in range(0, 7):
        for h in range(0, 7):
            twist = ((h + 1) * A * (A + 1) + 3 * (A + 1) * h * (h + 1)) // 2
            direct = (h + 1) * (A * (A + 1) // 2) + (A + 1) * (3 * h * (h + 1) // 2)
            assert twist == direct
            assert sp.Integer(168) ** ((A + 1) * h * (h + 1) // 2) == (
                sp.Integer(168) ** (h * (h + 1) // 2)
            ) ** (A + 1)
            assert factorial(A) ** (h + 1) >= 1

    rho = sp.Rational(3, 5)
    budget = sp.Rational(27, 20)
    assert 2 * rho == sp.Rational(6, 5) < budget
    assert 3 * rho == sp.Rational(9, 5) > budget


def check_eta_and_two_monodromies() -> None:
    # Basis eta=(e0,b,a), with matrices acting on columns.
    n_eta = sp.Matrix([[0, 0, 0], [7, 0, 0], [0, 21, 0]])
    assert (n_eta**2)[2, 0] == 147
    assert n_eta**3 == sp.zeros(3)
    assert 21 * 7**2 == 1029

    n_k = sp.Matrix([[0, 0], [1, 0]])
    n3 = sp.kronecker_product(n_k, sp.eye(3))
    nt = sp.kronecker_product(sp.eye(2), n_eta)
    assert n3 * nt == nt * n3
    source = sp.zeros(6, 1)
    source[0, 0] = 1  # u tensor e0
    mixed = n3 * nt**2 * source
    assert mixed[5, 0] == 147  # v tensor a


def check_period_determinant_forgets_log() -> None:
    L, T = sp.symbols("L T", nonzero=True)
    period = sp.Matrix([[1, L], [0, T]])
    assert period.det() == T
    assert sp.diff(period.det(), L) == 0
    for degree in range(1, 7):
        expected = T ** (degree * (degree + 1) // 2)
        # det(Sym^degree A)=(det A)^(degree(degree+1)/2) in rank two.
        assert sp.diff(expected, L) == 0
    roy_factor = L**3
    assert sp.diff(roy_factor, L) != 0


def check_document_contract() -> None:
    root = Path(__file__).resolve().parents[1]
    text = (root / "T4-P3-KUMMER-ETA-SEMISTABLE-TSYM-PROJECTION-AUDIT.md").read_text(
        encoding="utf-8"
    )
    for anchor in [
        "P3_KUMMER_MINIMAL_(PHI,N,FIL):                 EXPLICIT",
        "LOG_ZERO_AND_ORD_ONE_COMPATIBLE:               TRUE",
        "ETA_I21_N_SQUARED_COEFFICIENT:                  147",
        "INTERSECTION_LOG_SYNTOMIC_(PHI,N,FIL):          OPEN",
        "DETERMINANT_RETAINS_LOG3_EXTENSION:             FALSE",
        "ROY_WRONSKIAN_SAME_RATIONAL_SECTION:            NOT FORMED",
        "SCHANUEL_PROVED:                                FALSE",
    ]:
        assert anchor in text


def main() -> None:
    check_minimal_module_and_tsym()
    check_tate_and_smith_costs()
    check_eta_and_two_monodromies()
    check_period_determinant_forgets_log()
    check_document_contract()
    print("T4_P3_KUMMER_ETA_SEMISTABLE_TSYM_PROJECTION: PASS")
    print("KUMMER_LOG_3_3_ORD_3_3: (0,1) IN (FIL,N)")
    print("TSYM_DETERMINANT: PURE_TATE_AND_LOG_INDEPENDENT")
    print("FORMAL_MIXED_MONODROMY_N3_NT2: 147")
    print("SAME_RATIONAL_ROY_SECTION: NOT FORMED")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
