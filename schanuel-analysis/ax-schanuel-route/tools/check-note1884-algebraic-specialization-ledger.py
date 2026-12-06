#!/usr/bin/env python3
"""Exact finite ledgers for Note 1884; no transcendence claim is made."""

from math import comb, log

import sympy as sp


T, U, V = sp.symbols("T U V")


def index_set(r: int, degree: int) -> list[tuple[int, int]]:
    return [(i, j) for i in range(r) for j in range(degree - i + 1)]


def implicit_polynomial(r: int) -> sp.Poly:
    expression = sp.resultant(T**r - U, (1 - T)**r - V, T)
    polynomial = sp.Poly(expression, U, domain=sp.ZZ[V])
    if polynomial.LC() == -1:
        polynomial = -polynomial
    return polynomial


def check_substitution_degree_and_l1_bound() -> None:
    for r, degree in ((2, 3), (3, 5), (4, 7), (5, 8)):
        indices = index_set(r, degree)
        remainder = sum((2*i - 3*j + 1) * U**i * V**j
                        for i, j in indices)
        q = sp.Poly(sp.expand(remainder.subs({U: T**r, V: (1-T)**r})), T)
        assert q.degree() <= r * degree
        input_max = max(abs(2*i - 3*j + 1) for i, j in indices)
        output_max = max(abs(int(c)) for c in q.all_coeffs())
        assert output_max <= len(indices) * input_max * 2**(r*degree)


def check_degree_barrier_and_norm() -> None:
    for delta, d in ((2, 3), (3, 5), (5, 7)):
        p = sp.Poly(T**d - 2, T, domain=sp.ZZ)
        q = sp.Poly(sum((k + 1) * T**k for k in range(delta + 1)), T,
                    domain=sp.ZZ)
        assert p.is_irreducible and d > q.degree()
        assert sp.rem(q, p).as_expr() == q.as_expr()
        norm = sp.resultant(p.as_expr(), q.as_expr(), T)
        assert norm != 0 and int(norm) == norm


def product_formula_bound(delta: int, d: int, h_q: float, x: float) -> float:
    return (d * (h_q + log(delta + 1))
            + delta * (x + 0.5 * log(d + 1)))


def check_optimized_threshold() -> None:
    for delta in (1, 2, 5, 10, 40):
        h_q = 3.25
        x = 2.0
        values = [product_formula_bound(delta, d, h_q, x)
                  for d in range(delta + 1, delta + 9)]
        assert values[0] == min(values)
        assert values[0] > (delta + 1) * h_q
        assert product_formula_bound(delta, delta + 1, h_q, x + 1) > values[0]


def check_monic_division() -> None:
    for r in range(2, 7):
        f = implicit_polynomial(r)
        assert f.LC() == 1 and f.degree() == r
        degree = 2*r + 1
        g = sp.Poly(sum((i+j+1)*U**i*V**j
                        for i in range(degree + 1)
                        for j in range(degree + 1-i)), U, domain=sp.ZZ[V])
        _, remainder = sp.div(g, f)
        assert remainder.domain == sp.ZZ[V]
        assert remainder.degree() < r


def check_balanced_quartic_scaling() -> None:
    c = 0.2
    for r in (10, 30, 100, 300):
        degree = r
        delta = r * degree
        f_height = c * r**2
        certified_selected_budget = (delta + 1) * f_height
        assert certified_selected_budget >= c * r**4
        assert certified_selected_budget / r**4 < c * 1.02


def check_standard_monomial_count() -> None:
    for r in range(2, 9):
        for degree in range(r, 3*r):
            count = len(index_set(r, degree))
            expected = comb(degree + 2, 2) - comb(degree-r+2, 2)
            assert count == expected


def main() -> None:
    check_substitution_degree_and_l1_bound()
    check_degree_barrier_and_norm()
    check_optimized_threshold()
    check_monic_division()
    check_balanced_quartic_scaling()
    check_standard_monomial_count()
    print("Note 1884 algebraic-specialization ledgers: PASS")


if __name__ == "__main__":
    main()
