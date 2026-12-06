#!/usr/bin/env python3
"""Symbolic and numerical ledgers for Note 1635."""

import math
import sympy as sp


X, Y, U, V, Z, alpha = sp.symbols("X Y U V Z alpha", nonzero=True)


def same_up_to_nonzero_scalar(f, g, variables):
    pf = sp.Poly(sp.expand(f), *variables)
    pg = sp.Poly(sp.expand(g), *variables)
    assert pf.monoms() == pg.monoms()
    ratios = [
        sp.simplify(cf / cg)
        for cf, cg in zip(pf.coeffs(), pg.coeffs())
    ]
    assert ratios[0] != 0
    assert all(sp.simplify(r - ratios[0]) == 0 for r in ratios)


def power_image_resultants():
    # P(X,Z)=X-Z.  Clearing the denominator by n gives U-nZ.
    for n in range(1, 8):
        resultant = sp.resultant(U - n * Z, Z**n - V, Z)
        expected = U**n - n**n * V
        same_up_to_nonzero_scalar(resultant, expected, (U, V))
        poly = sp.Poly(resultant, U, V)
        assert poly.degree(U) == n
        assert poly.degree(V) == 1

    # P(X,Z)=Z^e-X.  The resultant is the delta-th power of the
    # irreducible image equation, delta=gcd(e,n).
    for e in range(1, 6):
        for n in range(1, 8):
            delta = math.gcd(e, n)
            resultant = sp.resultant(n * Z**e - U, Z**n - V, Z)
            image = U ** (n // delta) - n ** (n // delta) * V ** (e // delta)
            same_up_to_nonzero_scalar(
                resultant, sp.expand(image**delta), (U, V)
            )
            assert sp.Poly(image, U, V).degree(U) == n // delta
            assert sp.Poly(image, U, V).degree(V) == e // delta


def derivative_pullback():
    q = U**4 * V**3 + 2 * U**2 * V + 7 * V**2 + U
    d_target = sp.diff(q, U) + alpha * V * sp.diff(q, V)
    for n in range(1, 8):
        pullback = sp.expand(q.subs({U: n * X, V: Y**n}))
        d_source = sp.diff(pullback, X) + alpha * Y * sp.diff(pullback, Y)
        expected = n * d_target.subs({U: n * X, V: Y**n})
        assert sp.expand(d_source - expected) == 0


def d_target(f):
    return sp.expand(sp.diff(f, U) + alpha * V * sp.diff(f, V))


def prime_order_in_u(f, prime, limit=10):
    field = sp.QQ.frac_field(alpha, V)
    current = sp.Poly(sp.expand(f), U, domain=field)
    p = sp.Poly(sp.expand(prime), U, domain=field)
    order = 0
    while order < limit:
        quotient, remainder = sp.div(current, p)
        if not remainder.is_zero:
            break
        current = quotient
        order += 1
    return order


def hermite_prime_power_ledger():
    # Image primes for P=X-Y are P_n=U^n-n^n V.
    primes = [U**n - n**n * V for n in range(1, 5)]
    for prime in primes:
        assert prime_order_in_u(d_target(prime), prime) == 0

    multiplicities = [1, 2, 3, 2]
    q = sp.Integer(1)
    for prime, multiplicity in zip(primes, multiplicities):
        q *= prime**multiplicity
    q = sp.expand(q)

    for prime, multiplicity in zip(primes, multiplicities):
        current = q
        for r in range(multiplicity + 1):
            assert prime_order_in_u(current, prime) == multiplicity - r
            current = d_target(current)


def quotient_denominator_ledger():
    # A nonmonic relation of X-degree 2 and Y-degree 2.
    p2 = Y + 1
    p1 = Y**2 + 1
    p0 = 2 * Y + 3
    relation = p2 * X**2 + p1 * X + p0
    field = sp.QQ.frac_field(Y)
    modulus = sp.Poly(relation, X, domain=field)
    d, e = 2, 2

    for a in range(0, 8):
        t = max(0, a - d + 1)
        for n in range(1, 5):
            for b in range(0, 4):
                test = sum(
                    (i + j + 1) * (n * X) ** i * Y ** (n * j)
                    for i in range(a + 1)
                    for j in range(b + 1)
                )
                remainder = sp.rem(
                    sp.Poly(test, X, domain=field), modulus
                ).as_expr()
                cleared = sp.cancel(p2**t * remainder)
                polynomial = sp.Poly(cleared, X, Y)
                assert polynomial.degree(X) < d
                assert polynomial.degree(Y) <= n * b + t * e


def aggregate_degree_ledgers():
    d, e = 3, 5
    for n_max in range(1, 30):
        for multiplicity in range(1, 6):
            sum_t = multiplicity * n_max
            sum_nt = multiplicity * n_max * (n_max + 1) // 2
            lower_u = (d / e) * sum_nt
            lower_v = sum_t
            assert lower_u >= (d / e) * multiplicity * n_max**2 / 2
            assert lower_v == multiplicity * n_max

            # The elimination degree for a common bidegree-(a,b)
            # polynomial also pays sum n over all selected orbit points.
            a, b = 7, 11
            total_elimination_degree = (
                d * b * n_max * (n_max + 1) // 2
                + e * a * n_max
            )
            assert total_elimination_degree >= d * b * n_max**2 / 2


def value_and_height_ledgers():
    # Check the exact monomial derivative/substitution formula.
    i, j, r, n = 5, 3, 4, 7
    monomial = U**i * V**j
    derived = monomial
    for _ in range(r):
        derived = d_target(derived)
    substituted = sp.expand(derived.subs({U: n * X, V: Y**n}))
    formula = sum(
        sp.binomial(r, u)
        * sp.factorial(i)
        / sp.factorial(i - u)
        * (alpha * j) ** (r - u)
        * n ** (i - u)
        * X ** (i - u)
        * Y ** (n * j)
        for u in range(min(i, r) + 1)
    )
    assert sp.expand(substituted - formula) == 0

    # The beta coordinate contributes c*n*h(beta), while the orbit
    # substitution contributes a*log(n); both are nondecreasing.
    a, c, h_beta = 9, 4, 1.25
    costs = [a * math.log(n) + c * n * h_beta for n in range(1, 50)]
    assert all(y > x for x, y in zip(costs, costs[1:]))


def roy_waldschmidt_critical_ledger():
    # After division by D^2*h, Theorem 2.7 has the square-root factor
    # sqrt((h+log D)/(log h+log D)).  For fixed h it tends to one, not
    # zero, as D tends to infinity.
    for h in (10.0, 100.0, 1000.0):
        ratios = [
            math.sqrt((h + log_d) / (math.log(h) + log_d))
            for log_d in (1e2, 1e3, 1e4, 1e5)
        ]
        assert all(ratio > 1.0 for ratio in ratios)
        assert all(
            right < left for left, right in zip(ratios, ratios[1:])
        )
        assert abs(ratios[-1] - 1.0) < 0.01

    # In the complementary range h >> log D the factor grows like
    # sqrt(h/log h), so this range cannot satisfy the o(D^2*h) criterion.
    high_height = [
        math.sqrt((h + 10.0) / (math.log(h) + 10.0))
        for h in (1e2, 1e3, 1e4, 1e5)
    ]
    assert all(
        right > left for left, right in zip(high_height, high_height[1:])
    )


def relation_lift_and_orbit_efficiency():
    # Local model P=X^2+Y-3 at (lambda,theta)=(1,2):
    # eta=sqrt(3-gamma)=1-(gamma-2)/2+O((gamma-2)^2).
    eps = sp.symbols("eps")
    eta = sp.sqrt(1 - eps)
    assert sp.limit((eta - 1) / eps, eps, 0) == -sp.Rational(1, 2)

    # A common-field power packet keeps degree fixed but multiplies height
    # by N.  At critical input smallness D^2*h, normalized efficiency is
    # exactly 1/N in this optimistic ledger.
    degree, height = 100, 50.0
    base_smallness = degree**2 * height
    efficiencies = [
        base_smallness / (degree**2 * (n * height))
        for n in range(1, 50)
    ]
    assert efficiencies[0] == 1.0
    assert all(
        right < left for left, right in zip(efficiencies, efficiencies[1:])
    )
    for n, efficiency in enumerate(efficiencies, start=1):
        assert math.isclose(efficiency, 1.0 / n)


if __name__ == "__main__":
    power_image_resultants()
    derivative_pullback()
    hermite_prime_power_ledger()
    quotient_denominator_ledger()
    aggregate_degree_ledgers()
    value_and_height_ledgers()
    roy_waldschmidt_critical_ledger()
    relation_lift_and_orbit_efficiency()
    print("integer-orbit power-image curve checks: PASS")
