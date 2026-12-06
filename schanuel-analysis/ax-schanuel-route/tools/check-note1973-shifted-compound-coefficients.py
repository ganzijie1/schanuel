#!/usr/bin/env python3
"""Exact checks for Note 1973's shifted compound coefficient audit."""

from itertools import combinations
from math import comb, factorial

import sympy as sp


def convolve(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i + j] += x * y
    return out


def shifted_compound(n, d):
    """Coefficient matrix of (-1)^(d/2)(n+v)^d H_d."""
    falls = []
    for k in range(n + 1):
        p = [1]
        for j in range(k):
            p = convolve(p, [n - j, 1])
        falls.append(p)

    out = [[0] * (d + 1) for _ in range(d * n + 1)]
    for nodes in combinations(range(n + 1), d):
        scalar = (-1) ** (d // 2 + sum(nodes))
        for k in nodes:
            scalar *= comb(n, k) ** 2
        for i, p in enumerate(nodes):
            for q in nodes[i + 1:]:
                scalar *= (q - p) ** 2
        up = [1]
        vp = [1]
        for k in nodes:
            up = convolve(up, falls[k])
            vp = convolve(vp, [n - k, 1])
        for a, x in enumerate(up):
            for b, y in enumerate(vp):
                out[a][b] += scalar * x * y
    return out


def matrix_to_poly(coefficients, u, v):
    return sum(value * u ** a * v ** b
               for a, row in enumerate(coefficients)
               for b, value in enumerate(row) if value)


def common_factor(d, K):
    return sp.prod((K - j) ** (d - 1 - j) for j in range(d - 1))


def check_common_factor_and_leading_face():
    u, v = sp.symbols("u v")
    for d in (4, 6, 8):
        for n in range(d, min(d + 3, 10)):
            raw = sp.Poly(matrix_to_poly(shifted_compound(n, d), u, v),
                          u, v)
            phi = sp.Poly(common_factor(d, n + u), u)
            quotient = sp.div(raw, sp.Poly(phi.as_expr(), u, v))
            assert quotient[1].is_zero
            q = sp.Poly(quotient[0], u, v)
            expected_degree = d * (n - d + 1)
            assert q.degree(u) == expected_degree
            leading = sp.Poly(q.as_expr(), u).LC()
            delta_sq = sp.prod(factorial(j) ** 2 for j in range(1, d))
            constant = delta_sq * sp.prod(comb(n, q) ** 2
                                          for q in range(d))
            expected = constant * sp.prod(v + j for j in range(d))
            assert sp.expand(leading - expected) == 0


def normalized_r(n, u, v):
    raw = matrix_to_poly(shifted_compound(n, 4), u, v)
    scale = (n ** 6 * (n - 1) ** 4 * (n - 2) ** 2
             * common_factor(4, n + u))
    quotient, remainder = sp.div(sp.Poly(raw, u, v),
                                 sp.Poly(scale, u, v))
    assert remainder.is_zero
    return sp.Poly(quotient, u, v)


def check_d4_evidence_and_factor_quotient_no_go():
    u, v = sp.symbols("u v")
    for n in range(4, 21):
        raw = shifted_compound(n, 4)
        assert all(value > 0 for row in raw for value in row if value)

    r15 = normalized_r(15, u, v)
    assert r15.coeff_monomial(u ** 42 * v) == -42341222088

    raw21 = shifted_compound(21, 4)
    assert raw21[71][1] == -821565965071443452942390400000
    assert raw21[72][1] == -23850877995559037016236160000
    assert sum(value < 0 for row in raw21 for value in row) == 2


def check_elementary_symmetric_intervals_and_d2_obstruction():
    u = sp.symbols("u")
    for n in range(3, 9):
        for k in range(n + 1):
            interval = list(range(n - k + 1, n + 1))
            direct = sp.Poly(sp.prod(u + t for t in interval), u)
            for a in range(k + 1):
                elementary = sum(sp.prod(choice)
                                 for choice in combinations(interval, k - a))
                assert direct.coeff_monomial(u ** a) == elementary

    d2 = shifted_compound(4, 2)
    assert d2[5][1] == -320


if __name__ == "__main__":
    check_common_factor_and_leading_face()
    check_d4_evidence_and_factor_quotient_no_go()
    check_elementary_symmetric_intervals_and_d2_obstruction()
    print("Note 1973 shifted compound coefficient checks: PASS")
