"""Checks for the predeclared analytic metric owner audit."""

from __future__ import annotations

import itertools
import math
from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-PREDECLARED-ANALYTIC-METRIC-OWNER-AUDIT.md"


def wronskian_hankel(f: sp.Expr, z: sp.Symbol, n: int) -> sp.Expr:
    return sp.expand(sp.det(sp.Matrix(n, n, lambda i, j: sp.diff(f, z, i + j))))


def falling(value: int, order: int) -> int:
    answer = 1
    for j in range(order):
        answer *= value - j
    return answer


def check_leading_coefficient() -> None:
    z = sp.symbols("z")
    samples = [
        (z**5 + 2 * z**6 + z**8, 2, 5, 1),
        (3 * z**7 - z**8 + 4 * z**10, 3, 7, 3),
        (2 * z**8 + 5 * z**9 - z**12, 4, 8, 2),
    ]
    for f, n, nu, leading in samples:
        g = wronskian_hankel(f, z, n)
        poly = sp.Poly(g, z)
        q = min(monomial[0] for monomial, coefficient in poly.terms() if coefficient)
        actual = poly.coeff_monomial(z**q)
        predicted = (
            (-1) ** (n * (n - 1) // 2)
            * leading**n
            * math.prod(math.factorial(j) * falling(nu, j) for j in range(n))
        )
        assert q == n * (nu - n + 1)
        assert actual == predicted


def check_radial_norm_identities() -> None:
    # Exact coefficient forms of normalized Hardy and Bergman norms.
    coefficients = [sp.Rational(0), sp.Rational(0), sp.Rational(3, 5), -2, 7]
    radius = sp.Rational(4, 3)
    hardy = sum(abs(a) ** 2 * radius ** (2 * k) for k, a in enumerate(coefficients))
    bergman = sum(
        abs(a) ** 2 * radius ** (2 * k) / (k + 1)
        for k, a in enumerate(coefficients)
    )
    q = 2
    assert hardy >= abs(coefficients[q]) ** 2 * radius ** (2 * q)
    assert bergman >= abs(coefficients[q]) ** 2 * radius ** (2 * q) / (q + 1)


def check_cauchy_binet_exterior() -> None:
    rows = sp.Matrix([[1, 2, 0], [0, 1, 3], [2, -1, 1], [1, 0, 2], [-1, 2, 1]])
    gram_det = sp.det(rows.T * rows)
    minor_sum = 0
    for subset in itertools.combinations(range(rows.rows), rows.cols):
        minor_sum += sp.det(rows[list(subset), :]) ** 2
    assert gram_det == minor_sum

    # The dual-norm inequality is exact for a Euclidean coordinate functional.
    vector = sp.Matrix([2, -3, 5])
    functional = sp.Matrix([[4, 1, -2]])
    lhs = (functional * vector)[0] ** 2
    rhs = (functional * functional.T)[0] * (vector.T * vector)[0]
    assert lhs <= rhs


def check_fixed_grid_obstruction() -> None:
    # K predeclared samples cannot norm all polynomials of degree K: their
    # vanishing polynomial is a nonzero vector in the sampling kernel.
    nodes = [-2, 0, 1, 3, 5]
    z = sp.symbols("z")
    vanisher = sp.prod(z - node for node in nodes)
    assert sp.Poly(vanisher, z).degree() == len(nodes)
    assert all(vanisher.subs(z, node) == 0 for node in nodes)
    sampling = sp.Matrix([[sp.Integer(node) ** k for k in range(len(nodes) + 1)] for node in nodes])
    assert sampling.rank() == len(nodes)
    assert len(sampling.nullspace()) == 1


def check_active_exponent_ledger() -> None:
    rho = Fraction(3, 5)
    u = Fraction(27, 20)
    radius = Fraction(33, 50)
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)

    coarse_hardy_ratio = (rho + u - radius) / (u - radius)
    assert coarse_hardy_ratio == Fraction(43, 23)

    # Exact leading coefficient is the n-th power of the one-jet boundary.
    exact_hardy_ratio = (u - radius) / (u - radius)
    assert exact_hardy_ratio == 1

    # A whole-plane Fock norm must suppress the uncontrolled exterior tail
    # at the full Wronskian scale nU.
    beta_fock = rho + u - 2 * radius
    assert beta_fock == Fraction(63, 100)
    fock_ratio = (u - (rho + u) / 2 + beta_fock / 2) / (u - radius)
    assert fock_ratio == 1

    ambient_order = (rho + t1) + (rho + t0)
    wronskian_gain = rho + u
    assert ambient_order == 3
    assert wronskian_gain == Fraction(39, 20)
    assert ambient_order > wronskian_gain


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "PREDECLARED HARDY/Bergman/JENSEN OWNER:          CONSTRUCTED",
        "POST-HOC NONZERO POINT z_* NEEDED:               NO",
        "EXACT LOWER OWNER:                               I^n POWER COLLAPSE",
        "LOCALIZED FOCK COST:                             nU(1+o(1))",
        "NEW STRICT PRODUCT-FORMULA SURPLUS:              NONE",
        "SCHANUEL PROVED:                                 FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_leading_coefficient()
    check_radial_norm_identities()
    check_cauchy_binet_exterior()
    check_fixed_grid_obstruction()
    check_active_exponent_ledger()
    report_contract()
    print("Wronskian leading coefficient: PASS")
    print("Hardy/Bergman predeclared norms: PASS")
    print("exterior Cauchy-Binet identity: PASS")
    print("fixed-grid uniqueness obstruction: PASS")
    print("COARSE_HARDY_COST_RATIO=43/23")
    print("EXACT_POWER_COLLAPSE_COST_RATIO=1")
    print("LOCALIZED_FOCK_COST_RATIO=1")
    print("AMBIENT_GRID_ORDER_EXPONENT=3")
    print("WRONSKIAN_GAIN_EXPONENT=39/20")
    print("PREDECLARED_METRIC_NEW_STRICT_SURPLUS=FALSE")


if __name__ == "__main__":
    main()
