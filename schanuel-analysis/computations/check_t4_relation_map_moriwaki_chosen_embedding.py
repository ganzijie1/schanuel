"""Exact checks for the relation-map and chosen-embedding height audit."""

from __future__ import annotations

from math import comb, log
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-RELATION-MAP-MORIWAKI-CHOSEN-EMBEDDING-AUDIT.md"


def truncate_total(expr: sp.Expr, variables: tuple[sp.Symbol, ...], cutoff: int) -> sp.Expr:
    poly = sp.Poly(sp.expand(expr), *variables)
    kept = {
        monomial: coefficient
        for monomial, coefficient in poly.terms()
        if sum(monomial) <= cutoff
    }
    return sp.Poly.from_dict(kept, variables).as_expr()


def relation_normal_form_square() -> None:
    """Check q=(Y-2), including one application of D=d_Z+W d_W."""
    X = sp.symbols("X")
    a, b, m = 3, 2, 2
    base = m**a * 2 ** (m * b) * X**a
    first = (
        a * m ** (a - 1) * 2 ** (m * b) * X ** (a - 1)
        + b * m**a * 2 ** (m * b) * X**a
    )

    z = m * sp.log(2)
    analytic_base = z**a * sp.exp(b * z)
    analytic_first = a * z ** (a - 1) * sp.exp(b * z) + b * z**a * sp.exp(b * z)

    assert sp.simplify(base.subs(X, sp.log(2)) - analytic_base) == 0
    assert sp.simplify(first.subs(X, sp.log(2)) - analytic_first) == 0
    assert sp.Poly(base, X).content() == m**a * 2 ** (m * b)
    assert sp.Poly(first, X).content() > 1


def hasse_coordinate_determinant(cutoff: int = 3) -> None:
    """Check det(H_i -> c_i(exp(H_i)-1)) on the positive truncated ideal."""
    h1, h2 = sp.symbols("h1 h2")
    variables = (h1, h2)
    monomials = [
        h1**i * h2**j
        for degree in range(1, cutoff + 1)
        for i in range(degree + 1)
        for j in [degree - i]
    ]
    exponents = [
        (i, degree - i)
        for degree in range(1, cutoff + 1)
        for i in range(degree + 1)
    ]

    g1 = sum(2 * h1**r / sp.factorial(r) for r in range(1, cutoff + 1))
    g2 = sum(3 * h2**r / sp.factorial(r) for r in range(1, cutoff + 1))

    columns = []
    for i, j in exponents:
        image = truncate_total(g1**i * g2**j, variables, cutoff)
        poly = sp.Poly(image, *variables)
        columns.append([poly.coeff_monomial(mon) for mon in monomials])
    matrix = sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))

    exponent = comb(cutoff + 2, 3)
    assert matrix.det() == 6**exponent
    assert exponent == sum(i for i, _ in exponents)
    assert exponent == sum(j for _, j in exponents)


def koszul_determinant_cancellation() -> None:
    ell = 2
    exponent = sum((-1) ** degree * comb(ell - 1, degree - 1) for degree in range(1, ell + 1))
    assert exponent == 0


def atomic_product_formula_audit() -> None:
    """Adding a distinguished Archimedean atom alone breaks the Q product formula."""
    arch = log(2.0)
    finite_two = -log(2.0)
    assert abs(arch + finite_two) < 1e-14

    weight = 0.25
    unilateral_modified_sum = arch + finite_two + weight * arch
    assert unilateral_modified_sum > 0.0

    precision = 100.0
    distinguished_log_value = -precision
    compensating_positive_part = -weight * distinguished_log_value
    assert compensating_positive_part == weight * precision


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    anchors = (
        "EXPLICIT RELATION NORMAL-FORM MAP E_(q,N):             CONSTRUCTED",
        "STANDARD MORIWAKI MASS OF ONE CHOSEN EMBEDDING, b>0:   ZERO",
        "UNILATERALLY ADDED POSITIVE DIRAC MASS:                NOT PROPER",
        "POSITIVE ATOM IN SOME NEW PROPER ADELIC STRUCTURE:     NOT EXCLUDED",
        "POSITIVE ATOM WITH ZERO COMPENSATING COST:             IMPOSSIBLE",
        "ANCHORED RELATION COMPLEX:                             NEW CONJECTURAL INTERFACE",
        "SCHANUEL PROVED:                                       FALSE",
        "AnchoredRelationComplex(N,x,q_x,F,P_N)",
    )
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    relation_normal_form_square()
    print("relation normal-form/evaluation square: PASS")
    hasse_coordinate_determinant()
    print("truncated Hasse coordinate determinant: PASS")
    koszul_determinant_cancellation()
    print("complete Koszul determinant cancellation: PASS")
    atomic_product_formula_audit()
    print("chosen-embedding atomic product-formula audit: PASS")
    report_contract()
    print("ANCHORED_RELATION_COMPLEX=CONJECTURAL_INTERFACE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
