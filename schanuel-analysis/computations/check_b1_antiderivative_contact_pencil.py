"""Checks the B=1 antiderivative contact-pencil infinite-family theorem."""

from __future__ import annotations

from functools import reduce
from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp

from tropical_plucker_scan import prolongation_matrix_from_rows


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "B1-ANTIDERIVATIVE-CONTACT-PENCIL-INFINITE-FAMILY.md"
T, Z, W = sp.symbols("T Z W")

BASE = sp.expand(
    -2 * T * W * Z**2
    - 2 * T * W * Z
    - 2 * T * W
    - 22 * T * Z
    - T
    + 7 * W * Z**2
    - 13 * W * Z
    - 3 * W
    + 15 * Z**2
    + 32 * Z
    + 6
)


def derivation(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def primitive_integral(poly: sp.Expr) -> tuple[sp.Expr, int]:
    f = sp.expand(poly.subs(W, 0))
    g = sp.expand(sp.diff(poly, W).subs(W, 0))
    degree = sp.Poly(g, Z).degree()
    inverse = sp.expand(sum((-1) ** order * sp.diff(g, Z, order) for order in range(degree + 1)))
    raw = sp.expand(sp.integrate(f, Z) + W * inverse)
    value_0 = sp.expand(raw.subs({T: 0, Z: 0, W: 2}))
    value_1 = sp.expand(raw.subs({T: 1, Z: 1, W: 2}))
    normalized = sp.expand(raw - value_0 + T * (value_0 - value_1))

    polynomial = sp.Poly(normalized, T, Z, W)
    denominator = sp.ilcm(*(sp.denom(value) for value in polynomial.coeffs()))
    integral = sp.expand(denominator * normalized)
    content = reduce(gcd, (abs(int(value)) for value in sp.Poly(integral, T, Z, W).coeffs()))
    integral = sp.expand(integral / content)
    scale = denominator // content
    assert sp.expand(derivation(integral) - scale * poly) == 0
    return integral, scale


def jet_matrix(poly: sp.Expr, degree: int) -> sp.Matrix:
    jets = []
    current = poly
    for _ in range(degree + 2):
        jets.append(sp.Poly(sp.expand(current.subs(W, 2)), Z))
        current = derivation(current)
    return sp.Matrix(
        [[jet.coeff_monomial(Z**row) for jet in jets] for row in range(degree + 1)]
    )


def maximal_minor_gcd(matrix: sp.Matrix) -> sp.Poly:
    minors = [
        sp.Poly(sp.expand(matrix[:, columns].det()), T)
        for columns in combinations(range(matrix.cols), matrix.rows)
    ]
    nonzero = [minor for minor in minors if not minor.is_zero]
    return reduce(sp.gcd, nonzero).monic()


def check_stage(poly: sp.Expr, degree: int) -> None:
    assert sp.Poly(poly, Z, W, T).degree(Z) == degree
    assert sp.Poly(poly, Z, W, T).degree(W) == 1
    assert sp.Poly(poly, Z, W, T).degree(T) == 1
    coefficient_matrix = jet_matrix(poly, degree)

    # Few maximal minors suffice here: C has only d+2 columns and d+1 rows.
    assert maximal_minor_gcd(coefficient_matrix) == sp.Poly(T * (T - 1), T).monic()
    assert coefficient_matrix.subs(T, 0).rank() == degree
    assert coefficient_matrix.subs(T, 1).rank() == degree
    assert coefficient_matrix.subs(T, 2).rank() == degree + 1

    for value in (0, 1):
        veronese = sp.Matrix([[value**row for row in range(degree + 1)]])
        assert veronese * coefficient_matrix.subs(T, value) == sp.zeros(1, degree + 2)

    full = prolongation_matrix_from_rows(coefficient_matrix)
    nonconstant = full[1:, :]
    for value in (0, 1):
        assert full.subs(T, value).rank() == degree + 1
        assert nonconstant.subs(T, value).rank() == degree + 1
        left_kernel = full.subs(T, value).transpose().nullspace()
        assert len(left_kernel) == 1
        assert (left_kernel[0].transpose() * sp.diff(full, T)).rank() == 1

    leading_coefficient = sp.diff(coefficient_matrix, T)
    expected_leading_rank = degree + 1 if degree == 2 else degree
    assert leading_coefficient.rank() == expected_leading_rank
    leading_full = sp.diff(full, T)
    leading_nonconstant = sp.diff(nonconstant, T)
    if degree == 2:
        assert leading_nonconstant.rank() == 3
        assert leading_full.rank() == 4
    else:
        assert leading_nonconstant.rank() == degree
        assert leading_full.rank() == degree + 1

    print(
        f"d={degree} K={degree + 2} coefficient_rank="
        f"{coefficient_matrix.rank()} leading_ranks="
        f"({leading_nonconstant.rank()},{leading_full.rank()})"
    )


def check_base_profiles() -> None:
    coefficient_matrix = jet_matrix(BASE, 2)
    full = prolongation_matrix_from_rows(coefficient_matrix)
    plus_columns = ((0, 1, 4), (0, 1, 5), (0, 1, 6), (0, 1, 7), (0, 2, 4))
    full_columns = (
        (0, 1, 2, 4),
        (0, 1, 2, 5),
        (0, 1, 2, 6),
        (0, 1, 2, 7),
        (0, 1, 3, 4),
    )
    plus_minors = [sp.Poly(full[1:, columns].det(), T) for columns in plus_columns]
    full_minors = [sp.Poly(full[:, columns].det(), T) for columns in full_columns]
    assert reduce(sp.gcd, plus_minors).degree() == 0
    assert reduce(sp.gcd, full_minors).monic() == sp.Poly(T * (T - 1), T).monic()
    assert max(minor.degree() for minor in plus_minors) == 3
    assert max(minor.degree() for minor in full_minors) == 4


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "B1_K_EQ_A_PLUS_2_INFINITE_SAME_SOURCE_FAMILY:     PROVED",
        "ALL_HIGH_D_JETS_INCLUDED:                         PROVED",
        "FULL_PROLONGATION_GCD:                            T(T-1)",
        "NONCONSTANT_PROLONGATION_GCD:                     ONE",
        "PRIMITIVE_CERTIFICATE_DEFECT:                     ONE",
        "ACTIVE_GROWING_AB_OVER_K_DEFECT:                  OPEN",
    ):
        assert marker in text, marker


def main() -> None:
    check_base_profiles()
    poly = BASE
    for degree in range(2, 8):
        check_stage(poly, degree)
        if degree < 7:
            next_poly, _ = primitive_integral(poly)
            poly = next_poly
    check_report_contract()
    print("B1_ANTIDERIVATIVE_CONTACT_PENCIL_CHECK=PASS")


if __name__ == "__main__":
    main()
