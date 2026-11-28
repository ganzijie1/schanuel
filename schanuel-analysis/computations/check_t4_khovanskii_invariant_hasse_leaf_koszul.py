#!/usr/bin/env python3
"""Checks for the invariant Hasse-leaf/Koszul determinant audit."""

from __future__ import annotations

import math
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-KHOVANSKII-INVARIANT-HASSE-LEAF-KOSZUL-AUDIT.md"


def truncate(expr: sp.Expr, var: sp.Symbol, degree: int) -> sp.Expr:
    return sp.series(expr, var, 0, degree + 1).removeO().expand()


def monomial_substitution_det(lambdas: tuple[int, ...], truncation: int) -> int:
    ell = len(lambdas)
    determinant = 1

    def occupations(total: int, slots: int):
        if slots == 1:
            yield (total,)
            return
        for first in range(total + 1):
            for tail in occupations(total - first, slots - 1):
                yield (first,) + tail

    for degree in range(1, truncation + 1):
        for alpha in occupations(degree, ell):
            eigenvalue = 1
            for lam, power in zip(lambdas, alpha):
                eigenvalue *= lam**power
            determinant *= eigenvalue
    return determinant


def main() -> None:
    h = sp.symbols("h")
    for truncation in range(1, 9):
        exp_minus_one = truncate(sp.exp(h) - 1, h, truncation)
        recovered = truncate(sp.log(1 + exp_minus_one), h, truncation)
        assert sp.expand(recovered - h) == 0

    for truncation in range(1, 7):
        actual = monomial_substitution_det((2, 3), truncation)
        exponent = math.comb(truncation + 2, 3)
        assert actual == 6**exponent

    # det Sym^k(diag(2,3)) = 6^(k(k+1)/2) for ell=2.
    for degree in range(1, 9):
        actual = monomial_substitution_det((2, 3), degree)
        previous = monomial_substitution_det((2, 3), degree - 1)
        graded = actual // previous
        assert graded == 6 ** math.comb(degree + 1, 2)

    for ell in range(2, 9):
        koszul_exponent = sum(
            (-1) ** degree * math.comb(ell - 1, degree - 1)
            for degree in range(1, ell + 1)
        )
        assert koszul_exponent == 0

    text = REPORT.read_text(encoding="utf-8")
    required = (
        "KHOVANSKII FORMAL COORDINATE TRIVIALIZATION:          PROVED",
        "FULL TRUNCATED COORDINATE JACOBIAN EXPONENT:          binom(ell+T,ell+1)",
        "COMPLETE KOSZUL DETERMINANT REPETITION FOR ell>1:     CANCELLED",
        "WindowStableKhovanskiiHasseKoszulLift",
        "SCHANUEL PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker

    print("two-log Hasse formal inverse: PASS")
    print("truncated coordinate determinant exponent: PASS")
    print("symmetric-power determinant formula: PASS")
    print("complete Koszul determinant cancellation: PASS")
    print("KHOVANSKII_INVARIANT_HASSE_LEAF_KOSZUL=PASS")


if __name__ == "__main__":
    main()
