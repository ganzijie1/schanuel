#!/usr/bin/env python3
"""Exact finite audit for Note 1999's mixed Catalan integerization."""

from math import gcd, lcm
import importlib.util
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "catalan_explorer", HERE / "explore-cauchy-lift-catalan-rows.py"
)
CAT = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(CAT)


def polynomial_content(poly):
    answer = 0
    for coefficient in sp.Poly(poly, CAT.s, domain=sp.ZZ).all_coeffs():
        answer = gcd(answer, abs(int(coefficient)))
    return answer


def packet(n, beta_b, beta_q, g, h):
    length = n + beta_b + beta_q
    c_parameter = length + g
    p_rows, d_rows = CAT.catalan_rows(n, g, h, c_parameter)
    pa, pb = CAT.endpoint_matrices(p_rows, length)
    da, db = CAT.endpoint_matrices(d_rows, length)
    v = CAT.beta_matrix(n, length, beta_b, beta_q)
    w = CAT.beta_matrix(n, length, beta_b + 1, beta_q)
    matrix = (CAT.s * pa - pb) * v + (CAT.s * da - db) * w

    deltas = []
    for k in range(n):
        delta = 1
        for m in range(length):
            delta = lcm(delta, int(v[m, k].q), int(w[m, k].q))
        deltas.append(delta)
    cleared = matrix * sp.diag(*deltas)
    for entry in cleared:
        assert sp.Poly(entry, CAT.s, domain=sp.ZZ)

    determinant = sp.Poly(
        sp.expand(cleared.det(method="domain-ge")), CAT.s, domain=sp.ZZ
    )
    assert not determinant.is_zero
    content = polynomial_content(determinant)
    forced = 2 ** (g * g)
    assert content % forced == 0

    # The mirror reduction itself contributes exactly 2^g before the two
    # triangular Chebyshev determinants are charged.
    p_block = (CAT.s * pa - pb) * v * sp.diag(*deltas)
    d_block = (CAT.s * da - db) * w * sp.diag(*deltas)
    reduced_rows = [list(p_block.row(g))]
    reduced_rows += [list(p_block.row(g + d)) for d in range(1, g + 1)]
    reduced_rows += [list(d_block.row(g + d)) for d in range(1, g + 1)]
    reduced_rows += [list(cleared.row(r)) for r in range(2 * g + 1, n)]
    reduced = sp.Matrix(reduced_rows)
    assert sp.expand(determinant.as_expr() - 2**g * reduced.det()) == 0 or sp.expand(
        determinant.as_expr() + 2**g * reduced.det()
    ) == 0

    # Exact primitive evaluation under s=a/b.
    primitive = sp.Poly(
        sp.expand(determinant.as_expr() / content), CAT.s, domain=sp.ZZ
    )
    degree = primitive.degree()
    for numerator, denominator in ((5, 3), (8, 5), (11, 7)):
        assert gcd(numerator, denominator) == 1
        value = primitive.eval(sp.Rational(numerator, denominator))
        integer = sp.Integer(denominator) ** degree * value
        assert integer.q == 1 and integer != 0
        direct = matrix.subs(CAT.s, sp.Rational(numerator, denominator)).det()
        predicted = (
            sp.Rational(content, sp.prod(deltas))
            * integer
            / denominator**degree
        )
        assert direct == predicted
        assert abs(direct) >= sp.Rational(content, sp.prod(deltas) * denominator**degree)
        assert (denominator**n * sp.prod(deltas) * direct).q == 1

    return determinant.degree(), content, forced, tuple(deltas)


def main():
    cases = [
        (3, 1, 1, 1, 1),       # centred
        (4, 1, 1, 1, 1),       # one tail row
        (5, 1, 1, 2, 1),       # centred, larger reflection core
        (6, 1, 1, 2, 2),       # one tail row
        (7, 2, 1, 2, 1),       # two tail rows, different beta weight
    ]
    rows = []
    for case in cases:
        degree, content, forced, deltas = packet(*case)
        rows.append((case, degree, content // forced, deltas))
    assert all(residual >= 1 for _, _, residual, _ in rows)
    print("Note 1999 mixed Catalan integerization: PASS")
    for row in rows:
        print(row)


if __name__ == "__main__":
    main()
