#!/usr/bin/env python3
"""Exact checks for Note 1971's higher complementary Hankel audit."""

from fractions import Fraction
from math import comb, factorial
import random

import sympy as sp


def det(matrix):
    return sp.Matrix(matrix).det(method="domain-ge")


def check_complementary_identity():
    for n in range(3, 9):
        for d in range(2, n + 1, 2):
            m = n + 1 - d
            rho = [sp.Rational(k + 2, 2 * k + 3) for k in range(n + 1)]
            signed_moments = [sum((-1) ** k * rho[k] * k ** j
                                  for k in range(n + 1))
                              for j in range(2 * m - 1)]
            lhs = det([[signed_moments[i + j] for j in range(m)]
                       for i in range(m)])

            nu = [sum((-1) ** k * sp.binomial(n, k) ** 2 / rho[k] * k ** j
                      for k in range(n + 1))
                  for j in range(2 * d - 1)]
            hd = det([[nu[i + j] for j in range(d)] for i in range(d)])
            delta = sp.prod(factorial(j) for j in range(1, n + 1))
            constant = (delta ** 2
                        * sp.prod((-1) ** k * rho[k] for k in range(n + 1))
                        / factorial(n) ** (2 * d))
            assert sp.factor(lhs - constant * hd) == 0


def euler_hankel_from_roots(roots, order):
    z = sp.symbols("z")
    q = sp.prod(z - root for root in roots)
    values = []
    current = sp.expand(q)
    for _ in range(2 * order - 1):
        values.append(current.subs(z, 1))
        current = sp.expand(z * sp.diff(current, z))
    return sp.factor(det([[values[i + j] for j in range(order)]
                          for i in range(order)]))


def check_simple_root_counterexamples():
    plus = [sp.Rational(1, 3), sp.Rational(2, 3),
            sp.Rational(3, 2), sp.Rational(5, 2)]
    minus = [sp.Rational(2, 5), sp.Rational(3, 5),
             sp.Rational(9, 5), sp.Rational(11, 5)]
    assert euler_hankel_from_roots(plus, 2) == -sp.Rational(499, 1296)
    assert euler_hankel_from_roots(plus, 4) == sp.Rational(79775, 54)
    assert euler_hankel_from_roots(minus, 2) == -sp.Rational(7632, 15625)
    assert euler_hankel_from_roots(minus, 4) == -sp.Rational(20705328, 78125)


def special_hankel(n, K, c, d):
    falling = 1
    moments = [sp.Rational(0) for _ in range(2 * d - 1)]
    for k in range(n + 1):
        if k:
            falling *= K - k + 1
        weight = (sp.sympify((-1) ** k * comb(n, k) ** 2) * falling
                  * (1 - sp.Rational(k, 1) / c))
        power = 1
        for j in range(2 * d - 1):
            moments[j] += weight * power
            power *= k
    return det([[moments[i + j] for j in range(d)] for i in range(d)])


def base_moments(n, K, max_degree):
    falling = sp.Integer(1)
    weights = []
    for k in range(n + 1):
        if k:
            falling *= K - k + 1
        weights.append((-1) ** k * sp.binomial(n, k) ** 2 * falling)
    return [sum(weights[k] * k ** j for k in range(n + 1))
            for j in range(max_degree + 1)]


def check_hypergeometric_term_and_christoffel_split():
    # The signed coefficient is the terminating _4F_2 summand in (3.3).
    for n in range(4, 9):
        K = n + 3
        c = sp.Rational(3 * n + 1, 2)
        falling = sp.Integer(1)
        for k in range(n + 1):
            if k:
                falling *= K - k + 1
            direct = ((-1) ** k * sp.binomial(n, k) ** 2 * falling
                      * (1 - sp.Rational(k, 1) / c))
            hyper = (sp.rf(-n, k) ** 2 * sp.rf(-K, k)
                     * sp.rf(1 - c, k)
                     / (sp.rf(1, k) * sp.rf(-c, k) * sp.factorial(k)))
            assert sp.factor(direct - hyper) == 0

        for d in range(2, n + 1, 2):
            mu = base_moments(n, K, 2 * d)
            gram = sp.Matrix([[mu[i + j] for j in range(d)]
                              for i in range(d)])
            delta = det(gram)
            rhs = sp.Matrix([-mu[i + d] for i in range(d)])
            coefficients = list(gram.inv() * rhs)
            pd_at_c = c ** d + sum(coefficients[j] * c ** j
                                   for j in range(d))
            assert sp.factor(special_hankel(n, K, c, d)
                             - delta * pd_at_c / c ** d) == 0


def check_eventual_k_leading_subset():
    # Cauchy--Binet's unique highest-K-degree subset is the rightmost d-set.
    K = sp.symbols("K")
    for n in range(4, 9):
        c = sp.Rational(2 * n + 1, 2)
        for d in range(2, n + 1, 2):
            value = sp.Poly(sp.expand(special_hankel(n, K, c, d)), K)
            top = list(range(n - d + 1, n + 1))
            degree = sum(top)
            vandermonde_sq = sp.prod((top[j] - top[i]) ** 2
                                     for i in range(d)
                                     for j in range(i + 1, d))
            expected = (sp.prod((-1) ** k * sp.binomial(n, k) ** 2
                                * (1 - sp.Rational(k, 1) / c)
                                for k in top)
                        * vandermonde_sq)
            assert value.degree() == degree
            assert sp.factor(value.LC() - expected) == 0
            assert sp.sign(expected) == (-1) ** (d // 2)


def check_d4_shifted_coefficient_evidence():
    u, v = sp.symbols("u v")
    expected_counts = {4: 51, 5: 71, 6: 91, 7: 111}
    for n, expected_count in expected_counts.items():
        shifted = sp.cancel((n + v) ** 4
                            * special_hankel(n, n + u, n + v, 4))
        polynomial = sp.Poly(shifted, u, v)
        assert len(polynomial.terms()) == expected_count
        assert all(coefficient > 0 for coefficient in polynomial.coeffs())


def check_compound_chamber_evidence():
    for n in range(2, 15):
        c_values = [sp.Rational(n + 1), sp.Rational(2 * n + 1, 2),
                    sp.Rational(3 * n + 2, 2), sp.Rational(2 * n + 3)]
        for K in range(n, n + 5):
            for c in c_values:
                for d in range(2, n + 1, 2):
                    value = special_hankel(n, K, c, d)
                    assert sp.sign(value) == (-1) ** (d // 2)

    generator = random.Random(1971)
    for _ in range(200):
        n = generator.randint(2, 22)
        K = generator.randint(n, n + 80)
        c = sp.Rational(generator.randint(2 * n + 1, 6 * n + 20), 2)
        d = generator.choice(list(range(2, n + 1, 2)))
        assert sp.sign(special_hankel(n, K, c, d)) == (-1) ** (d // 2)


if __name__ == "__main__":
    check_complementary_identity()
    check_simple_root_counterexamples()
    check_hypergeometric_term_and_christoffel_split()
    check_eventual_k_leading_subset()
    check_d4_shifted_coefficient_evidence()
    check_compound_chamber_evidence()
    print("Note 1971 higher complementary-Hankel checks: PASS")
