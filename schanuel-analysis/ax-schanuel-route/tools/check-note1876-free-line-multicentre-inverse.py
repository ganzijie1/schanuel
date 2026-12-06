#!/usr/bin/env python3
"""Exact ledgers for Note 1876; no transcendence theorem is claimed."""

from fractions import Fraction

import sympy as sp


def index_set(r: int, degree: int) -> list[tuple[int, int]]:
    return [(i, j) for i in range(r) for j in range(degree - i + 1)]


def determinant_valuations(r: int, degree: int) -> tuple[int, int]:
    ns = [degree - i + 1 for i in range(min(r - 1, degree) + 1)]
    v0 = sum(
        n * (n - 1) // 2 * (r * i + 1)
        + r * i * n * sum(ns[i + 1 :])
        for i, n in enumerate(ns)
    )
    ms = [min(r, degree - j + 1) for j in range(degree + 1)]
    v1 = sum(
        m * (m - 1) // 2 * (r * j + 1)
        + r * j * m * sum(ms[j + 1 :])
        for j, m in enumerate(ms)
    )
    return v0, v1


def balanced_closed_forms(r: int) -> tuple[int, int]:
    v0 = r * (3*r**5 + 15*r**4 - 5*r**3 - 55*r**2 + 122*r + 40) // 120
    v1 = r * (r - 1) * (3*r**4 + 18*r**3 + 33*r**2 + 38*r + 80) // 120
    return v0, v1


def check_reconstruction() -> None:
    tau = Fraction(2, 5)
    for r, degree in ((1, 2), (2, 2), (2, 3), (3, 3)):
        indices = index_set(r, degree)
        nodes = [tau ** (r*i) * (1-tau) ** (r*j) for i, j in indices]
        assert len(nodes) == len(set(nodes))
        m = len(nodes)
        matrix = sp.Matrix([[sp.Rational(nodes[a].numerator, nodes[a].denominator) ** q
                             for a in range(m)] for q in range(m)])
        eta = sp.Matrix([a + 1 for a in range(m)])
        values = matrix * eta
        assert matrix.det() != 0
        assert matrix.inv() * values == eta

        # Last-value coefficient of inverse row a is exactly 1/d_a.
        inverse = matrix.inv()
        for a, node in enumerate(nodes):
            denominator = Fraction(1)
            for b, other in enumerate(nodes):
                if a != b:
                    denominator *= node - other
            expected = sp.Rational(denominator.denominator, denominator.numerator)
            assert inverse[a, m - 1] == expected


def polynomial_order(poly: sp.Expr, variable: sp.Symbol, point: int) -> int:
    shifted = sp.Poly(sp.expand(poly.subs(variable, variable + point)), variable)
    return min(monomial[0] for monomial, coefficient in shifted.terms() if coefficient)


def check_collision_formulas() -> None:
    t = sp.symbols("t")
    # Small symbolic cases audit both equal-index and unequal-index branches.
    # Larger cases are checked by the exact integer sums below rather than by
    # expanding a rapidly growing Vandermonde product.
    for r in range(1, 4):
        for degree in range(1, 4):
            indices = index_set(r, degree)
            nodes = [t ** (r*i) * (1-t) ** (r*j) for i, j in indices]
            product = sp.Integer(1)
            for a in range(len(nodes)):
                for b in range(a + 1, len(nodes)):
                    product *= nodes[b] - nodes[a]
            expected0, expected1 = determinant_valuations(r, degree)
            assert polynomial_order(product, t, 0) == expected0
            assert polynomial_order(product, t, 1) == expected1


def check_balanced_forms_and_scales() -> None:
    for r in range(1, 30):
        assert determinant_valuations(r, r) == balanced_closed_forms(r)
    ratios0 = []
    ratios1 = []
    row_ratios = []
    for r in (20, 40, 80, 160):
        v0, v1 = balanced_closed_forms(r)
        m = r * (r + 3) // 2
        ratios0.append(Fraction(v0, r**6))
        ratios1.append(Fraction(v1, r**6))
        row_ratios.append(Fraction(2*v0, m*r**4))
    assert abs(float(ratios0[-1]) - 1/40) < 0.001
    assert abs(float(ratios1[-1]) - 1/40) < 0.001
    assert abs(float(row_ratios[-1]) - 1/10) < 0.01


def main() -> None:
    check_reconstruction()
    check_collision_formulas()
    check_balanced_forms_and_scales()
    print("Note 1876 free-line multicentre inverse ledgers: PASS")


if __name__ == "__main__":
    main()
