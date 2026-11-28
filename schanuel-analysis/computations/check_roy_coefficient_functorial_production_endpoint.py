"""Low-memory exact checks for the Roy-coefficient functorial endpoint."""

from __future__ import annotations

import itertools
import math
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "ROY-COEFFICIENT-FUNCTORIAL-PRODUCTION-ENDPOINT.md"
Z, W, U, V = sp.symbols("Z W U V")


def derivation(poly: sp.Expr) -> sp.Expr:
    return sp.diff(poly, Z) + W * sp.diff(poly, W)


def direct_matrix(coefficients, relation_lambda=0, include_v_multipliers=True):
    """Reduce by V=lambda*U and read coefficients in 1,U,U^2 (or U^3)."""
    a0, a1, a2, b0, b1, b2 = coefficients
    poly = a0 + a1 * Z + a2 * Z**2 + (b0 + b1 * Z + b2 * Z**2) * W
    multipliers = (sp.Integer(1), V) if include_v_multipliers else (sp.Integer(1),)
    columns = []
    max_degree = 3 if include_v_multipliers and relation_lambda else 2
    for m in (0, 1):
        for k in (0, 1):
            jet = poly if k == 0 else derivation(poly)
            translated = sp.expand(jet.subs({Z: m * U + V, W: 3 * 2**m}))
            for multiplier in multipliers:
                reduced = sp.Poly(
                    sp.expand(multiplier * translated).subs(V, relation_lambda * U), U
                )
                columns.append([reduced.coeff_monomial(U**d) for d in range(max_degree + 1)])
    return sp.Matrix.hstack(*[sp.Matrix(column) for column in columns])


def formula_matrix(coefficients):
    a0, a1, a2, b0, b1, b2 = coefficients
    g0 = a0 + 3 * b0
    g1 = a1 + 3 * (b0 + b1)
    c0 = a0 + 6 * b0
    c1 = a1 + 6 * b1
    c2 = a2 + 6 * b2
    d0 = a1 + 6 * (b0 + b1)
    d1 = 2 * a2 + 6 * b1 + 12 * b2
    d2 = 6 * b2
    return sp.Matrix([
        [g0, 0, g1, 0, c0, 0, d0, 0],
        [0, 0, 0, 0, c1, 0, d1, 0],
        [0, 0, 0, 0, c2, 0, d2, 0],
    ])


def determinantal_content(matrix: sp.Matrix, size: int) -> int:
    values = [
        abs(int(matrix[:, cols].det()))
        for cols in itertools.combinations(range(matrix.cols), size)
    ]
    return math.gcd(*values)


def check_symbolic_compiler():
    symbols = sp.symbols("a0 a1 a2 b0 b1 b2")
    assert direct_matrix(symbols) == formula_matrix(symbols)

    # Check the monomial D^k formula before substitution.
    for i, j, k in itertools.product(range(4), repeat=3):
        lhs = Z**i * W**j
        for _ in range(k):
            lhs = derivation(lhs)
        rhs = sum(
            sp.binomial(k, r)
            * sp.factorial(i) // sp.factorial(i - r)
            * j ** (k - r)
            * Z ** (i - r)
            * W**j
            for r in range(min(k, i) + 1)
        )
        assert sp.expand(lhs - rhs) == 0


def check_rank_content_return():
    checked = 0
    for coefficients in itertools.product(range(-2, 3), repeat=6):
        if not any(coefficients) or math.gcd(*map(abs, coefficients)) != 1:
            continue
        matrix = formula_matrix(coefficients)
        boundary = matrix[1:, :]
        delta = int(matrix[1, 4] * matrix[2, 6] - matrix[2, 4] * matrix[1, 6])
        g0, g1 = int(matrix[0, 0]), int(matrix[0, 2])
        if delta == 0 or (g0 == 0 and g1 == 0):
            continue
        assert boundary.rank() == 2 and matrix.rank() == 3
        returned_factor = math.gcd(abs(g0), abs(g1))
        assert determinantal_content(boundary, 2) == abs(delta)
        assert determinantal_content(matrix, 3) == returned_factor * abs(delta)
        u, v, gcd_value = sp.gcdex(sp.Integer(g0), sp.Integer(g1))
        assert u * g0 + v * g1 == gcd_value
        if int(gcd_value) < 0:
            u, v, gcd_value = -u, -v, -gcd_value
        returned = sp.Matrix([int(u), 0, int(v), 0, 0, 0, 0, 0])
        assert boundary * returned == sp.zeros(2, 1)
        assert abs(int((matrix[0, :] * returned)[0])) == returned_factor
        checked += 1
        if checked >= 400:
            break
    assert checked == 400


def denominator(numerator: int, denominator_value: int) -> int:
    denominator_value = abs(denominator_value)
    return denominator_value // math.gcd(denominator_value, abs(numerator))


def check_localization_formula():
    samples = [
        (1, 2, 3, 2, -1, 1),
        (2, 2, 1, 0, 0, 1),
        (1, -2, 2, 1, 2, -1),
        (-1, 1, 2, 2, -2, 1),
    ]
    for coefficients in samples:
        matrix = formula_matrix(coefficients)
        c0, d0 = int(matrix[0, 4]), int(matrix[0, 6])
        c1, c2 = int(matrix[1, 4]), int(matrix[2, 4])
        d1, d2 = int(matrix[1, 6]), int(matrix[2, 6])
        delta = c1 * d2 - c2 * d1
        if delta == 0:
            continue
        n1 = c0 * d2 - c2 * d0
        n2 = -c0 * d1 + c1 * d0
        localization = math.lcm(denominator(n1, delta), denominator(n2, delta))
        lam1 = sp.Rational(n1, delta)
        lam2 = sp.Rational(n2, delta)
        assert lam1 * c1 + lam2 * c2 == c0
        assert lam1 * d1 + lam2 * d2 == d0
        assert (localization * lam1).q == 1
        assert (localization * lam2).q == 1
        for smaller in range(1, localization):
            assert (smaller * lam1).q != 1 or (smaller * lam2).q != 1


def check_specializations_and_nonrecovery():
    prototype = (1, 2, 3, 2, -1, 1)
    matrix = formula_matrix(prototype)
    assert matrix == sp.Matrix([
        [7, 0, 5, 0, 13, 0, 8, 0],
        [0, 0, 0, 0, -4, 0, 12, 0],
        [0, 0, 0, 0, 9, 0, 6, 0],
    ])
    assert determinantal_content(matrix[1:, :], 2) == 132
    assert determinantal_content(matrix, 3) == 132

    second = (2, 2, 1, 0, 0, 1)
    matrix2 = formula_matrix(second)
    assert matrix2.rank() == 3 and matrix2[1:, :].rank() == 2
    assert math.gcd(abs(int(matrix2[0, 0])), abs(int(matrix2[0, 2]))) == 2
    assert max(map(abs, prototype)) <= 3 and max(map(abs, second)) <= 3
    assert math.gcd(*map(abs, prototype)) == math.gcd(*map(abs, second)) == 1

    constant = formula_matrix((1, 0, 0, 0, 0, 0))
    assert constant.rank() == 1 and constant[1:, :].rank() == 0

    # Same P, different prime normal forms V=0 and V=U.
    mod_v = direct_matrix(prototype, relation_lambda=0, include_v_multipliers=False)
    mod_v_minus_u = direct_matrix(prototype, relation_lambda=1, include_v_multipliers=False)
    assert mod_v.shape == mod_v_minus_u.shape == (3, 4)
    assert mod_v != mod_v_minus_u


def check_report_scope():
    text = REPORT.read_text(encoding="utf-8")
    anchors = [
        "M_N(p_N)=sum_(i,j) p_(i,j) T_(N,i,j)",
        "SAME-P COORDINATE-PRIME PARAMETRIC ENDPOINT             EMITTED",
        "ARBITRARY-PRIME SATURATED TENSOR T_N                    OPEN",
        "FINITE-CUTOFF FREA                                      OPEN",
        "SCHANUEL                                                NOT CLAIMED",
    ]
    for anchor in anchors:
        assert anchor in text, anchor


def main():
    check_symbolic_compiler()
    check_rank_content_return()
    check_localization_formula()
    check_specializations_and_nonrecovery()
    check_report_scope()
    print("PASS: Roy-coefficient functorial production endpoint")


if __name__ == "__main__":
    main()
